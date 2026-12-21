#include "math.hpp"
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

struct Vertex {
    float x, y;       // screen-space position in pixels
    float ndcZ;       // post-divide depth in [-1,1]
    float clipW;      // original clip-space w; used for perspective-correct varyings
    gfx::Vec2 uv;
};
struct Color { std::uint8_t r{},g{},b{}; };

static float edge(gfx::Vec2 a, gfx::Vec2 b, gfx::Vec2 p) {
    return (p.x-a.x)*(b.y-a.y) - (p.y-a.y)*(b.x-a.x);
}
static void drawLine(std::vector<Color>& pixels, int width, int height,
                     int x0, int y0, int x1, int y1, Color color) {
    // Bresenham's integer error accumulator: supports every line octant.
    const int dx=std::abs(x1-x0), sx=(x0<x1) ? 1 : -1;
    const int dy=-std::abs(y1-y0), sy=(y0<y1) ? 1 : -1;
    int error=dx+dy;
    for (;;) {
        if (x0>=0 && x0<width && y0>=0 && y0<height)
            pixels[static_cast<std::size_t>(y0*width+x0)]=color;
        if (x0==x1 && y0==y1) break;
        const int twice=2*error;
        if (twice>=dy) { error+=dy; x0+=sx; }
        if (twice<=dx) { error+=dx; y0+=sy; }
    }
}
static Color checker(float u, float v) {
    const int x=static_cast<int>(std::floor(u*8.0f));
    const int y=static_cast<int>(std::floor(v*8.0f));
    const bool light=((x+y)&1)==0;
    return light ? Color{225,185,70} : Color{35,95,155};
}
static void writePPM(const char* path, int w, int h, const std::vector<Color>& pixels) {
    std::ofstream out(path, std::ios::binary);
    if (!out) throw std::runtime_error("cannot open output image");
    out << "P6\n" << w << ' ' << h << "\n255\n";
    for (const Color c : pixels) {
        const char rgb[3]={static_cast<char>(c.r),static_cast<char>(c.g),static_cast<char>(c.b)};
        out.write(rgb,3);
    }
}

int main() {
    constexpr int width=640, height=420;
    const Color background{18,24,35};
    std::vector<Color> colorBuffer(width*height,background);
    std::vector<float> depthBuffer(width*height,std::numeric_limits<float>::infinity());

    // These vertices are already in screen space. clipW values demonstrate
    // the perspective-correct interpolation formula used after projection.
    const std::array<Vertex,3> tri{{
        {105.0f, 65.0f, 0.25f, 1.0f, {0.0f,0.0f}},
        {555.0f,105.0f, 0.65f, 2.5f, {1.0f,0.0f}},
        {275.0f,365.0f, 0.45f, 1.4f, {0.5f,1.0f}}
    }};

    const gfx::Vec2 a{tri[0].x,tri[0].y}, b{tri[1].x,tri[1].y}, c{tri[2].x,tri[2].y};
    const float area=edge(a,b,c);
    if (std::fabs(area)<1e-6f) throw std::runtime_error("degenerate triangle");
    const int minX=std::max(0,static_cast<int>(std::floor(std::min({a.x,b.x,c.x}))));
    const int maxX=std::min(width-1,static_cast<int>(std::ceil(std::max({a.x,b.x,c.x}))));
    const int minY=std::max(0,static_cast<int>(std::floor(std::min({a.y,b.y,c.y}))));
    const int maxY=std::min(height-1,static_cast<int>(std::ceil(std::max({a.y,b.y,c.y}))));

    for (int y=minY;y<=maxY;++y) {
        for (int x=minX;x<=maxX;++x) {
            const gfx::Vec2 p{static_cast<float>(x)+0.5f,static_cast<float>(y)+0.5f}; // pixel center
            float l0=edge(b,c,p)/area;
            float l1=edge(c,a,p)/area;
            float l2=edge(a,b,p)/area;
            constexpr float eps=-1e-6f;
            if (l0<eps || l1<eps || l2<eps) continue;

            // NDC depth is linearly interpolated in screen space.
            const float z=l0*tri[0].ndcZ + l1*tri[1].ndcZ + l2*tri[2].ndcZ;
            const std::size_t index=static_cast<std::size_t>(y*width+x);
            if (z>=depthBuffer[index]) continue;
            depthBuffer[index]=z;

            // Smooth varyings require reciprocal-w correction after projection.
            const float q0=l0/tri[0].clipW;
            const float q1=l1/tri[1].clipW;
            const float q2=l2/tri[2].clipW;
            const float denom=q0+q1+q2;
            const float u=(q0*tri[0].uv.x+q1*tri[1].uv.x+q2*tri[2].uv.x)/denom;
            const float v=(q0*tri[0].uv.y+q1*tri[1].uv.y+q2*tri[2].uv.y)/denom;
            colorBuffer[index]=checker(u,v);
        }
    }
    // Draw the triangle outline using integer Bresenham line steps.
    const Color outline{245,245,245};
    drawLine(colorBuffer,width,height,static_cast<int>(a.x),static_cast<int>(a.y),static_cast<int>(b.x),static_cast<int>(b.y),outline);
    drawLine(colorBuffer,width,height,static_cast<int>(b.x),static_cast<int>(b.y),static_cast<int>(c.x),static_cast<int>(c.y),outline);
    drawLine(colorBuffer,width,height,static_cast<int>(c.x),static_cast<int>(c.y),static_cast<int>(a.x),static_cast<int>(a.y),outline);
    writePPM("rasterizer.ppm",width,height,colorBuffer);
    std::cout << "Rasterized triangle: " << width << 'x' << height
              << ", bounding box [" << minX << ',' << minY << "]-[" << maxX << ',' << maxY << "]\n"
              << "Bresenham triangle outline: enabled\n"
              << "Perspective-correct UV interpolation: enabled\n"
              << "Wrote rasterizer.ppm\n";
}
