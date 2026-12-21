// NOT EXECUTED in the build environment: no GLSL compiler/OpenGL context installed.
#version 460 core
in vec3 vWorldNormal;
out vec4 FragColor;

void main() {
    vec3 N = normalize(vWorldNormal);
    FragColor = vec4(N * 0.5 + 0.5, 1.0);
}
