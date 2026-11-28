from conan import ConanFile
from conan.tools.cmake import CMake, cmake_layout

class VectornavDriverLib(ConanFile):
    name = "vndriverlib"
    # version comes from CI (conan create . --version=<release tag>)
    settings = "os", "compiler", "build_type", "arch"
    generators = "CMakeDeps", "CMakeToolchain"
    exports_sources = "CMakeLists.txt", "src/*", "include/*"

    def layout(self):
        cmake_layout(self)

    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()

    def package(self):
        cmake = CMake(self)
        cmake.install()

    def package_info(self):
        self.cpp_info.libs = ["vncxx"]
        # headers include each other as "libvncxx/x.h" and as "x.h"
        self.cpp_info.includedirs = ["include", "include/libvncxx"]
        if self.settings.os in ["Linux", "FreeBSD"]:
            self.cpp_info.system_libs.append("pthread")
        self.cpp_info.set_property("cmake_target_name", "vndriverlib::vndriverlib")
