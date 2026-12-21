#include "math.hpp"
#include <algorithm>
#include <array>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <iostream>
#include <memory>
#include <random>
#include <vector>

using gfx::Vec3;

struct Ray {
    Vec3 origin;
    Vec3 direction;
};

struct AABB {
    Vec3 minimum;
    Vec3 maximum;
};

static float component(Vec3 value, int axis) {
    if (axis == 0) return value.x;
    if (axis == 1) return value.y;
    return value.z;
}

static AABB merge(AABB a, AABB b) {
    return {
        {std::min(a.minimum.x,b.minimum.x), std::min(a.minimum.y,b.minimum.y), std::min(a.minimum.z,b.minimum.z)},
        {std::max(a.maximum.x,b.maximum.x), std::max(a.maximum.y,b.maximum.y), std::max(a.maximum.z,b.maximum.z)}
    };
}

// Slab intersection. Handles near-parallel ray components without dividing by zero.
static bool hitAABB(const Ray& ray, const AABB& box, float tMin, float tMax, float& entry) {
    for (int axis = 0; axis < 3; ++axis) {
        const float origin = component(ray.origin, axis);
        const float direction = component(ray.direction, axis);
        const float lo = component(box.minimum, axis);
        const float hi = component(box.maximum, axis);
        if (std::fabs(direction) < 1.0e-8f) {
            if (origin < lo || origin > hi) return false;
            continue;
        }
        float t0 = (lo - origin) / direction;
        float t1 = (hi - origin) / direction;
        if (t0 > t1) std::swap(t0, t1);
        tMin = std::max(tMin, t0);
        tMax = std::min(tMax, t1);
        if (tMax < tMin) return false;
    }
    entry = tMin;
    return true;
}

struct Node {
    AABB bounds{};
    std::unique_ptr<Node> left;
    std::unique_ptr<Node> right;
    std::vector<std::size_t> objectIds;
    bool leaf() const { return !left && !right; }
};

static float centroidAxis(const AABB& box, int axis) {
    return 0.5f * (component(box.minimum,axis) + component(box.maximum,axis));
}

static std::unique_ptr<Node> buildBVH(const std::vector<AABB>& boxes, std::vector<std::size_t> ids) {
    auto node = std::make_unique<Node>();
    node->bounds = boxes[ids.front()];
    for (std::size_t i = 1; i < ids.size(); ++i) node->bounds = merge(node->bounds, boxes[ids[i]]);
    if (ids.size() <= 2) {
        node->objectIds = std::move(ids);
        return node;
    }

    const Vec3 extent = node->bounds.maximum - node->bounds.minimum;
    int axis = 0;
    if (extent.y > extent.x && extent.y >= extent.z) axis = 1;
    else if (extent.z > extent.x && extent.z > extent.y) axis = 2;
    const std::size_t middle = ids.size() / 2;
    std::nth_element(ids.begin(), ids.begin() + static_cast<std::ptrdiff_t>(middle), ids.end(),
        [&](std::size_t a, std::size_t b) {
            return centroidAxis(boxes[a],axis) < centroidAxis(boxes[b],axis);
        });
    std::vector<std::size_t> leftIds(ids.begin(), ids.begin() + static_cast<std::ptrdiff_t>(middle));
    std::vector<std::size_t> rightIds(ids.begin() + static_cast<std::ptrdiff_t>(middle), ids.end());
    node->left = buildBVH(boxes, std::move(leftIds));
    node->right = buildBVH(boxes, std::move(rightIds));
    return node;
}

struct HitResult {
    bool hit = false;
    std::size_t objectId = 0;
    float distance = 0.0f;
};

static HitResult bruteForce(const Ray& ray, const std::vector<AABB>& boxes, std::uint64_t& tests) {
    HitResult result;
    result.distance = 1.0e30f;
    for (std::size_t i = 0; i < boxes.size(); ++i) {
        ++tests;
        float t = 0.0f;
        if (hitAABB(ray,boxes[i],0.001f,result.distance,t)) {
            result = {true,i,t};
        }
    }
    return result;
}

static void traverse(const Node& node, const Ray& ray, HitResult& result,
                     std::uint64_t& nodeTests, std::uint64_t& objectTests,
                     const std::vector<AABB>& boxes) {
    ++nodeTests;
    float nodeEntry = 0.0f;
    const float tMax = result.hit ? result.distance : 1.0e30f;
    if (!hitAABB(ray,node.bounds,0.001f,tMax,nodeEntry)) return;

    if (node.leaf()) {
        for (std::size_t id : node.objectIds) {
            ++objectTests;
            float t = 0.0f;
            const float currentMax = result.hit ? result.distance : 1.0e30f;
            if (hitAABB(ray,boxes[id],0.001f,currentMax,t)) result = {true,id,t};
        }
        return;
    }
    if (node.left) traverse(*node.left,ray,result,nodeTests,objectTests,boxes);
    if (node.right) traverse(*node.right,ray,result,nodeTests,objectTests,boxes);
}

int main() {
    constexpr std::size_t objectCount = 96;
    constexpr int rayCount = 400;
    std::mt19937 rng(0xBADC0DEu);
    std::uniform_real_distribution<float> yDist(-8.0f,8.0f);
    std::uniform_real_distribution<float> zDist(-8.0f,8.0f);
    std::uniform_real_distribution<float> radiusDist(0.25f,0.9f);

    std::vector<AABB> boxes;
    boxes.reserve(objectCount);
    for (std::size_t i = 0; i < objectCount; ++i) {
        const float x = -5.0f + static_cast<float>(i) * 0.22f;
        const Vec3 center{x,yDist(rng),zDist(rng)};
        const float radius = radiusDist(rng);
        boxes.push_back({center - Vec3{radius,radius,radius}, center + Vec3{radius,radius,radius}});
    }

    std::vector<std::size_t> ids(objectCount);
    for (std::size_t i = 0; i < objectCount; ++i) ids[i] = i;
    const std::unique_ptr<Node> root = buildBVH(boxes,std::move(ids));

    std::uniform_real_distribution<float> directionDist(-0.3f,0.3f);
    std::uint64_t bruteTests = 0, bvhNodeTests = 0, bvhObjectTests = 0;
    int hitCount = 0;
    for (int i = 0; i < rayCount; ++i) {
        const Ray ray{{-10.0f,yDist(rng),zDist(rng)}, gfx::normalize(Vec3{1.0f,directionDist(rng),directionDist(rng)})};
        const HitResult brute = bruteForce(ray,boxes,bruteTests);
        HitResult accelerated;
        accelerated.distance = 1.0e30f;
        traverse(*root,ray,accelerated,bvhNodeTests,bvhObjectTests,boxes);
        if (brute.hit != accelerated.hit || (brute.hit && brute.objectId != accelerated.objectId)) {
            std::cerr << "BVH/brute-force mismatch on ray " << i << '\n';
            return 1;
        }
        if (brute.hit) ++hitCount;
    }

    const std::uint64_t bruteEquivalent = static_cast<std::uint64_t>(rayCount) * objectCount;
    const std::uint64_t bvhTotal = bvhNodeTests + bvhObjectTests;
    std::cout << "BVH median-split correctness: PASS (" << objectCount << " AABBs, " << rayCount << " rays, " << hitCount << " hits)\n"
              << "Brute-force object-box tests: " << bruteTests << '\n'
              << "BVH node tests: " << bvhNodeTests << "; leaf object-box tests: " << bvhObjectTests << '\n'
              << "Total BVH box tests: " << bvhTotal << " vs " << bruteEquivalent << " brute-force tests\n"
              << "Note: deterministic synthetic AABB benchmark, not a universal speedup claim.\n";
    return 0;
}
