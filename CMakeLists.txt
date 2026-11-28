cmake_minimum_required(VERSION 3.10)
project(libvncxx CXX)
include(GNUInstallDirs)

set(SOURCE
        src/attitude.cpp
        src/compositedata.cpp
        src/conversions.cpp
        src/criticalsection.cpp
        src/dllvalidator.cpp
        src/error_detection.cpp
        src/event.cpp
        src/ezasyncdata.cpp
        src/memoryport.cpp
        src/packet.cpp
        src/packetfinder.cpp
        src/port.cpp
        src/position.cpp
        src/rtcmlistener.cpp
        src/rtcmmessage.cpp
        src/searcher.cpp
        src/sensors.cpp
        src/serialport.cpp
        src/thread.cpp
        src/types.cpp
        src/util.cpp
        src/utilities.cpp
        src/vntime.cpp
)

add_library(libvncxx ${SOURCE})

# built file is libvncxx.a instead of liblibvncxx.a
set_target_properties(libvncxx PROPERTIES OUTPUT_NAME vncxx)

# the driver uses pthreads (thread.cpp, criticalsection.cpp)
find_package(Threads REQUIRED)
target_link_libraries(libvncxx PUBLIC Threads::Threads)

target_include_directories(libvncxx PUBLIC 
    $<INSTALL_INTERFACE:include/libvncxx>
    $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
)

install(
    TARGETS libvncxx
    ARCHIVE DESTINATION ${CMAKE_INSTALL_LIBDIR}
    LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR}
    RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR}
)

install(
    DIRECTORY include/
    DESTINATION ${CMAKE_INSTALL_INCLUDEDIR}
    FILES_MATCHING PATTERN "*.h" 
)
