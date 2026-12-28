cmake_minimum_required(VERSION 3.26)
project(papilio_wings_python LANGUAGES C)

add_subdirectory(native)
find_package(Python3 3.11 REQUIRED COMPONENTS Interpreter Development.SABIModule)
Python3_add_library(_native MODULE USE_SABI 3.11 WITH_SOABI
    bindings/bind.c bindings/bind_buffer.c bindings/bind_rel.c bindings/bind_prepared.c)
target_link_libraries(_native PRIVATE papilio_wings)
set_target_properties(_native PROPERTIES
    C_STANDARD 11 C_STANDARD_REQUIRED YES C_EXTENSIONS NO)
install(TARGETS _native DESTINATION papilio_wings)
