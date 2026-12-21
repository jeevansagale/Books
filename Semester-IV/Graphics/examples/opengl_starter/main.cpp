// Optional interactive starter. Requires generated GLAD 2 + GLFW 3.4+.
// This file is not built by the dependency-free CPU demo CMake project.
#include <glad/gl.h>
#include <GLFW/glfw3.h>
#include <array>
#include <cstdlib>
#include <iostream>
#include <string>

static GLuint compileShader(GLenum type, const char* source) {
    const GLuint shader=glCreateShader(type);
    glShaderSource(shader,1,&source,nullptr);
    glCompileShader(shader);
    GLint ok=GL_FALSE; glGetShaderiv(shader,GL_COMPILE_STATUS,&ok);
    if (!ok) {
        GLint size=0; glGetShaderiv(shader,GL_INFO_LOG_LENGTH,&size);
        std::string log(static_cast<std::size_t>(size),'\0');
        glGetShaderInfoLog(shader,size,nullptr,log.data());
        std::cerr << "Shader compile error:\n" << log << '\n';
        glDeleteShader(shader); return 0;
    }
    return shader;
}
static GLuint makeProgram(const char* vsSource,const char* fsSource) {
    const GLuint vs=compileShader(GL_VERTEX_SHADER,vsSource);
    const GLuint fs=compileShader(GL_FRAGMENT_SHADER,fsSource);
    if (!vs || !fs) { if(vs)glDeleteShader(vs); if(fs)glDeleteShader(fs); return 0; }
    const GLuint program=glCreateProgram();
    glAttachShader(program,vs); glAttachShader(program,fs); glLinkProgram(program);
    glDeleteShader(vs); glDeleteShader(fs);
    GLint ok=GL_FALSE; glGetProgramiv(program,GL_LINK_STATUS,&ok);
    if (!ok) {
        GLint size=0; glGetProgramiv(program,GL_INFO_LOG_LENGTH,&size);
        std::string log(static_cast<std::size_t>(size),'\0');
        glGetProgramInfoLog(program,size,nullptr,log.data());
        std::cerr << "Program link error:\n" << log << '\n';
        glDeleteProgram(program); return 0;
    }
    return program;
}
int main() {
    if (!glfwInit()) { std::cerr << "glfwInit failed\n"; return EXIT_FAILURE; }
    glfwWindowHint(GLFW_CONTEXT_VERSION_MAJOR,4);
    glfwWindowHint(GLFW_CONTEXT_VERSION_MINOR,6);
    glfwWindowHint(GLFW_OPENGL_PROFILE,GLFW_OPENGL_CORE_PROFILE);
    GLFWwindow* window=glfwCreateWindow(960,540,"Graphics Pipeline Starter",nullptr,nullptr);
    if (!window) { std::cerr << "Could not create an OpenGL 4.6 context\n"; glfwTerminate(); return EXIT_FAILURE; }
    glfwMakeContextCurrent(window);
    if (!gladLoadGL(reinterpret_cast<GLADloadfunc>(glfwGetProcAddress))) {
        std::cerr << "GLAD could not load OpenGL entry points\n";
        glfwDestroyWindow(window); glfwTerminate(); return EXIT_FAILURE;
    }
    std::cout << "Renderer: " << glGetString(GL_RENDERER) << "\n"
              << "OpenGL: " << glGetString(GL_VERSION) << "\n";

    const char* vs=R"(#version 460 core
        layout(location=0) in vec3 aPosition;
        layout(location=1) in vec3 aColor;
        out vec3 vColor;
        void main(){ gl_Position=vec4(aPosition,1.0); vColor=aColor; }
    )";
    const char* fs=R"(#version 460 core
        in vec3 vColor; out vec4 FragColor;
        void main(){ FragColor=vec4(vColor,1.0); }
    )";
    const GLuint program=makeProgram(vs,fs);
    if (!program) { glfwDestroyWindow(window); glfwTerminate(); return EXIT_FAILURE; }

    const std::array<float,18> vertices={
         0.0f,  0.65f, 0.0f, 1.0f,0.2f,0.2f,
        -0.65f,-0.55f, 0.0f, 0.2f,1.0f,0.2f,
         0.65f,-0.55f, 0.0f, 0.2f,0.3f,1.0f
    };
    GLuint vao=0,vbo=0;
    glGenVertexArrays(1,&vao); glGenBuffers(1,&vbo);
    glBindVertexArray(vao);
    glBindBuffer(GL_ARRAY_BUFFER,vbo);
    glBufferData(GL_ARRAY_BUFFER,static_cast<GLsizeiptr>(vertices.size()*sizeof(float)),vertices.data(),GL_STATIC_DRAW);
    glVertexAttribPointer(0,3,GL_FLOAT,GL_FALSE,6*sizeof(float),reinterpret_cast<void*>(0));
    glEnableVertexAttribArray(0);
    glVertexAttribPointer(1,3,GL_FLOAT,GL_FALSE,6*sizeof(float),reinterpret_cast<void*>(3*sizeof(float)));
    glEnableVertexAttribArray(1);
    glBindVertexArray(0);

    while (!glfwWindowShouldClose(window)) {
        if (glfwGetKey(window,GLFW_KEY_ESCAPE)==GLFW_PRESS) glfwSetWindowShouldClose(window,GLFW_TRUE);
        int width=0,height=0; glfwGetFramebufferSize(window,&width,&height);
        glViewport(0,0,width,height);
        glClearColor(0.035f,0.05f,0.08f,1.0f);
        glClear(GL_COLOR_BUFFER_BIT);
        glUseProgram(program);
        glBindVertexArray(vao);
        glDrawArrays(GL_TRIANGLES,0,3);
        glfwSwapBuffers(window);
        glfwPollEvents();
    }
    glDeleteBuffers(1,&vbo); glDeleteVertexArrays(1,&vao); glDeleteProgram(program);
    glfwDestroyWindow(window); glfwTerminate();
}
