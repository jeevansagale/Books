#include "math.hpp"
#include <algorithm>
#include <atomic>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <random>
#include <stdexcept>
#include <thread>
#include <vector>

using gfx::Vec3;
static constexpr float PI=3.14159265358979323846f;
struct Ray { Vec3 origin, direction; Vec3 at(float t) const { return origin+direction*t; } };
enum class Material { Diffuse, Metal, Glass };
struct Sphere { Vec3 center; float radius; Vec3 albedo; Material material; float fuzz{}; };
struct Hit { float t{}; Vec3 point, normal; const Sphere* sphere{}; bool frontFace{}; };

static float random01(std::mt19937& rng) {
    return std::uniform_real_distribution<float>(0.0f,1.0f)(rng);
}
static Vec3 randomInUnitSphere(std::mt19937& rng) {
    for (;;) {
        Vec3 p{2*random01(rng)-1,2*random01(rng)-1,2*random01(rng)-1};
        if (gfx::dot(p,p)<1.0f) return p;
    }
}
static Vec3 randomCosineDirection(Vec3 normal, std::mt19937& rng) {
    // Cosine-weighted hemisphere sample; for a Lambertian BRDF, f*cos/pdf
    // reduces to the material albedo, which is the path throughput update below.
    const float r1=random01(rng), r2=random01(rng);
    const float phi=2.0f*PI*r1;
    const float radius=std::sqrt(r2);
    const float z=std::sqrt(1.0f-r2);
    const float x=radius*std::cos(phi), y=radius*std::sin(phi);
    const Vec3 w=normal;
    const Vec3 helper=std::fabs(w.x)>0.9f ? Vec3{0,1,0} : Vec3{1,0,0};
    const Vec3 v=gfx::normalize(gfx::cross(w,helper));
    const Vec3 u=gfx::cross(v,w);
    return gfx::normalize(u*x+v*y+w*z);
}
static Vec3 reflect(Vec3 v, Vec3 n) { return v-n*(2.0f*gfx::dot(v,n)); }
static bool refract(Vec3 uv, Vec3 n, float eta, Vec3& out) {
    const float cosTheta=std::min(gfx::dot(uv*-1.0f,n),1.0f);
    const Vec3 perpendicular=(uv+n*cosTheta)*eta;
    const float k=1.0f-gfx::dot(perpendicular,perpendicular);
    if (k<0.0f) return false;
    out=perpendicular-n*std::sqrt(k);
    return true;
}
static float schlick(float cosine, float refractionIndex) {
    float r0=(1-refractionIndex)/(1+refractionIndex); r0*=r0;
    return r0+(1-r0)*std::pow(1-cosine,5.0f);
}
static bool hitSphere(const Ray& ray, const Sphere& s, float tMin, float tMax, Hit& hit) {
    const Vec3 oc=ray.origin-s.center;
    const float a=gfx::dot(ray.direction,ray.direction);
    const float halfB=gfx::dot(oc,ray.direction);
    const float c=gfx::dot(oc,oc)-s.radius*s.radius;
    const float discriminant=halfB*halfB-a*c;
    if (discriminant<0.0f) return false;
    const float root=std::sqrt(discriminant);
    float t=(-halfB-root)/a;
    if (t<tMin || t>tMax) { t=(-halfB+root)/a; if (t<tMin || t>tMax) return false; }
    hit.t=t; hit.point=ray.at(t); hit.sphere=&s;
    const Vec3 outward=(hit.point-s.center)/s.radius;
    hit.frontFace=gfx::dot(ray.direction,outward)<0.0f;
    hit.normal=hit.frontFace ? outward : outward*-1.0f;
    return true;
}
static bool worldHit(const Ray& ray, const std::vector<Sphere>& world, Hit& closest) {
    Hit temp; bool found=false; float closestT=std::numeric_limits<float>::infinity();
    for (const Sphere& s:world) {
        if (hitSphere(ray,s,0.001f,closestT,temp)) { found=true; closestT=temp.t; closest=temp; }
    }
    return found;
}
static Vec3 trace(Ray ray, const std::vector<Sphere>& world, std::mt19937& rng) {
    Vec3 attenuation{1,1,1};
    for (int depth=0;depth<10;++depth) {
        Hit hit;
        if (!worldHit(ray,world,hit)) {
            const Vec3 unit=gfx::normalize(ray.direction);
            const float t=0.5f*(unit.y+1.0f);
            const Vec3 sky=Vec3{1,1,1}*(1.0f-t)+Vec3{0.48f,0.68f,1.0f}*t;
            return {attenuation.x*sky.x,attenuation.y*sky.y,attenuation.z*sky.z};
        }
        const Sphere& s=*hit.sphere;
        Vec3 direction;
        if (s.material==Material::Diffuse) {
            direction=randomCosineDirection(hit.normal,rng);
        } else if (s.material==Material::Metal) {
            direction=reflect(gfx::normalize(ray.direction),hit.normal)+randomInUnitSphere(rng)*s.fuzz;
            if (gfx::dot(direction,hit.normal)<=0.0f) return {0,0,0};
        } else {
            const float eta=hit.frontFace ? (1.0f/1.5f) : 1.5f;
            const Vec3 unit=gfx::normalize(ray.direction);
            const float cosTheta=std::min(gfx::dot(unit*-1.0f,hit.normal),1.0f);
            Vec3 refracted;
            if (!refract(unit,hit.normal,eta,refracted) || random01(rng)<schlick(cosTheta,1.5f))
                direction=reflect(unit,hit.normal);
            else direction=refracted;
        }
        attenuation={attenuation.x*s.albedo.x,attenuation.y*s.albedo.y,attenuation.z*s.albedo.z};
        ray={hit.point,direction};
    }
    return {0,0,0}; // maximum path depth reached
}
static unsigned char toByte(float linear) {
    const float gamma=std::sqrt(std::max(0.0f,linear));
    return static_cast<unsigned char>(255.999f*std::clamp(gamma,0.0f,0.999f));
}
static void writePPM(const char* path,int w,int h,const std::vector<Vec3>& pixels) {
    std::ofstream out(path,std::ios::binary);
    if (!out) throw std::runtime_error("cannot open image output");
    out << "P6\n" << w << ' ' << h << "\n255\n";
    for (Vec3 c:pixels) { const char rgb[3]={static_cast<char>(toByte(c.x)),static_cast<char>(toByte(c.y)),static_cast<char>(toByte(c.z))}; out.write(rgb,3); }
}
int main() {
    constexpr int width=320,height=180,samples=32;
    const float aspect=static_cast<float>(width)/height;
    const float viewportHeight=2.0f, viewportWidth=aspect*viewportHeight, focalLength=1.0f;
    const Vec3 origin{0,0,0};
    const Vec3 horizontal{viewportWidth,0,0}, vertical{0,viewportHeight,0};
    const Vec3 lowerLeft=origin-horizontal/2.0f-vertical/2.0f-Vec3{0,0,focalLength};
    const std::vector<Sphere> world={
        {{0.0f,-100.5f,-2.0f},100.0f,{0.72f,0.72f,0.72f},Material::Diffuse,0},
        {{-0.75f,0.0f,-2.0f},0.5f,{0.8f,0.25f,0.18f},Material::Diffuse,0},
        {{0.55f,0.0f,-2.2f},0.5f,{0.85f,0.88f,0.92f},Material::Metal,0.08f},
        {{1.55f,0.05f,-2.7f},0.55f,{0.98f,0.98f,0.98f},Material::Glass,0}
    };
    // Each pixel owns its RNG stream. Results are deterministic regardless of
    // which worker claims a tile, and workers only write disjoint image ranges.
    constexpr int tileHeight = 8;
    constexpr std::uint32_t baseSeed = 0xC0FFEEu;
    const unsigned int reportedThreads = std::max(1u, std::thread::hardware_concurrency());
    const int tileCount = (height + tileHeight - 1) / tileHeight;
    const unsigned int workerCount = std::min(reportedThreads, static_cast<unsigned int>(tileCount));
    std::atomic<int> nextTile{0};
    std::vector<Vec3> image(static_cast<std::size_t>(width * height));
    const auto renderStart = std::chrono::steady_clock::now();
    std::vector<std::thread> workers;
    workers.reserve(workerCount);

    for (unsigned int worker = 0; worker < workerCount; ++worker) {
        workers.emplace_back([&]() {
            for (;;) {
                const int yBegin = nextTile.fetch_add(tileHeight, std::memory_order_relaxed);
                if (yBegin >= height) break;
                const int yEnd = std::min(yBegin + tileHeight, height);
                for (int y = yBegin; y < yEnd; ++y) {
                    for (int x = 0; x < width; ++x) {
                        const std::uint32_t pixelId = static_cast<std::uint32_t>(y * width + x);
                        std::mt19937 rng(baseSeed ^ (pixelId * 0x9E3779B9u));
                        Vec3 sum{};
                        for (int sample = 0; sample < samples; ++sample) {
                            const float u = (static_cast<float>(x) + random01(rng)) / static_cast<float>(width);
                            const float v = (static_cast<float>(y) + random01(rng)) / static_cast<float>(height);
                            const Vec3 target = lowerLeft + horizontal * u + vertical * v;
                            sum = sum + trace({origin, target - origin}, world, rng);
                        }
                        image[static_cast<std::size_t>(y * width + x)] = sum / static_cast<float>(samples);
                    }
                }
            }
        });
    }
    for (std::thread& worker : workers) worker.join();
    const auto renderEnd = std::chrono::steady_clock::now();
    const auto elapsedMs = std::chrono::duration_cast<std::chrono::milliseconds>(renderEnd - renderStart).count();

    writePPM("raytracer.ppm", width, height, image);
    std::cout << "Path-traced spheres: " << width << 'x' << height << " @ " << samples << " samples/pixel\n"
              << "Materials: diffuse, metal, dielectric glass\n"
              << "Tile scheduler: " << workerCount << " worker threads, " << tileHeight << " rows/tile\n"
              << "Deterministic per-pixel RNG seed: 0xC0FFEE\n"
              << "Render time: " << elapsedMs << " ms (measurement only; no speedup claim)\n"
              << "Wrote raytracer.ppm\n";
}
