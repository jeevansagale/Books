// NOT EXECUTED in the build environment: no GLSL compiler/OpenGL context installed.
#version 460 core
layout(location = 0) out vec4 FragColor;
in vec2 vUV;
uniform sampler2D uScene;

void main() {
    vec3 color = texture(uScene, vUV).rgb;
    float luminance = dot(color, vec3(0.2126, 0.7152, 0.0722));
    FragColor = vec4(vec3(luminance), 1.0);
}
