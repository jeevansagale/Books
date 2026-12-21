#pragma once
#include <array>
#include <cmath>
#include <stdexcept>

namespace gfx {
struct Vec2 { float x{}, y{}; };
struct Vec3 {
    float x{}, y{}, z{};
    Vec3 operator+(Vec3 b) const { return {x+b.x, y+b.y, z+b.z}; }
    Vec3 operator-(Vec3 b) const { return {x-b.x, y-b.y, z-b.z}; }
    Vec3 operator*(float s) const { return {x*s, y*s, z*s}; }
    Vec3 operator/(float s) const { return {x/s, y/s, z/s}; }
};
struct Vec4 { float x{}, y{}, z{}, w{}; };

inline float dot(Vec3 a, Vec3 b) { return a.x*b.x + a.y*b.y + a.z*b.z; }
inline Vec3 cross(Vec3 a, Vec3 b) {
    return {a.y*b.z-a.z*b.y, a.z*b.x-a.x*b.z, a.x*b.y-a.y*b.x};
}
inline float length(Vec3 v) { return std::sqrt(dot(v,v)); }
inline Vec3 normalize(Vec3 v) {
    const float len = length(v);
    if (len <= 1e-8f) throw std::domain_error("cannot normalize a zero-length vector");
    return v / len;
}

// Column-major storage. Access by (row, column); multiply column vectors: M * v.
struct Mat4 {
    std::array<float,16> e{};
    float& at(int row, int col) { return e[static_cast<std::size_t>(col*4+row)]; }
    float at(int row, int col) const { return e[static_cast<std::size_t>(col*4+row)]; }

    static Mat4 identity() {
        Mat4 m{};
        for (int i=0;i<4;++i) m.at(i,i)=1.0f;
        return m;
    }
    static Mat4 translation(Vec3 t) {
        Mat4 m=identity();
        m.at(0,3)=t.x; m.at(1,3)=t.y; m.at(2,3)=t.z;
        return m;
    }
    static Mat4 scale(Vec3 s) {
        Mat4 m=identity();
        m.at(0,0)=s.x; m.at(1,1)=s.y; m.at(2,2)=s.z;
        return m;
    }
    static Mat4 rotationZ(float radians) {
        Mat4 m=identity();
        const float c=std::cos(radians), s=std::sin(radians);
        m.at(0,0)=c; m.at(0,1)=-s;
        m.at(1,0)=s; m.at(1,1)=c;
        return m;
    }
    static Mat4 perspectiveOpenGL(float fovyRadians, float aspect, float nearZ, float farZ) {
        if (!(aspect>0.0f && nearZ>0.0f && farZ>nearZ))
            throw std::invalid_argument("invalid perspective parameters");
        const float f=1.0f/std::tan(fovyRadians*0.5f);
        Mat4 m{};
        m.at(0,0)=f/aspect;
        m.at(1,1)=f;
        m.at(2,2)=-(farZ+nearZ)/(farZ-nearZ);
        m.at(2,3)=-(2.0f*farZ*nearZ)/(farZ-nearZ);
        m.at(3,2)=-1.0f;
        return m;
    }
};

inline Mat4 operator*(const Mat4& a, const Mat4& b) {
    Mat4 out{};
    for (int r=0;r<4;++r)
        for (int c=0;c<4;++c)
            for (int k=0;k<4;++k)
                out.at(r,c) += a.at(r,k)*b.at(k,c);
    return out;
}
inline Vec4 operator*(const Mat4& m, Vec4 v) {
    const float a[4]={v.x,v.y,v.z,v.w};
    float o[4]{};
    for (int r=0;r<4;++r)
        for (int c=0;c<4;++c)
            o[r]+=m.at(r,c)*a[c];
    return {o[0],o[1],o[2],o[3]};
}
} // namespace gfx
