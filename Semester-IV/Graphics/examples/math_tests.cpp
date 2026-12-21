#include "math.hpp"
#include <cmath>
#include <iostream>
#include <stdexcept>

static void check(bool condition, const char* message) {
    if (!condition) throw std::runtime_error(message);
}
static bool near(float a, float b, float eps=1e-4f) { return std::fabs(a-b)<eps; }
int main() {
    using namespace gfx;
    const Vec3 x{1,0,0}, y{0,1,0};
    check(near(dot(x,y),0), "orthogonal vectors must have dot product zero");
    const Vec3 z=cross(x,y);
    check(near(z.x,0) && near(z.y,0) && near(z.z,1), "right-handed cross product failed");
    const Vec3 n=normalize({0,3,4});
    check(near(length(n),1), "normalized vector must have unit length");

    const Mat4 model=Mat4::translation({2,3,4}) * Mat4::scale({2,2,2});
    const Vec4 p=model*Vec4{1,1,1,1};
    check(near(p.x,4) && near(p.y,5) && near(p.z,6) && near(p.w,1), "column-vector matrix composition failed");

    const float halfPi = 1.57079632679f;
    const Mat4 trs = Mat4::translation({2,0,0}) * Mat4::rotationZ(halfPi) * Mat4::scale({2,1,1});
    const Vec4 transformed = trs * Vec4{1,1,0,1};
    check(near(transformed.x,1) && near(transformed.y,2) && near(transformed.z,0) && near(transformed.w,1),
          "T*R*S worked example failed");

    // OpenGL-style perspective maps the near/far camera-space planes to NDC z=-1/+1.
    const Mat4 proj=Mat4::perspectiveOpenGL(1.0471975512f, 16.0f/9.0f, 0.1f, 100.0f);
    const Vec4 nearClip=proj*Vec4{0,0,-0.1f,1};
    const Vec4 farClip =proj*Vec4{0,0,-100.0f,1};
    check(near(nearClip.z/nearClip.w,-1.0f), "OpenGL near plane should map to NDC -1");
    check(near(farClip.z/farClip.w,1.0f), "OpenGL far plane should map to NDC +1");

    std::cout << "dot(x,y) = " << dot(x,y) << '\n'
              << "cross(x,y) = (" << z.x << ", " << z.y << ", " << z.z << ")\n"
              << "normalize(0,3,4) length = " << length(n) << '\n'
              << "M * (1,1,1,1) = (" << p.x << ", " << p.y << ", " << p.z << ", " << p.w << ")\n"
              << "T*R*S * (1,1,0,1) = (" << transformed.x << ", " << transformed.y << ", " << transformed.z << ", " << transformed.w << ")\n"
              << "OpenGL perspective near/far NDC z = " << nearClip.z/nearClip.w
              << ", " << farClip.z/farClip.w << '\n'
              << "All math checks: PASS\n";
}
