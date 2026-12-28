cmake_minimum_required(VERSION 3.26)
project(wings LANGUAGES C)

add_library(wings STATIC src/rows.c src/project.c src/keys.c src/map.c src/group.c src/stats.c src/order.c src/lookup.c src/join.c src/set.c)
target_include_directories(wings PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include")
set_target_properties(wings PROPERTIES
    C_STANDARD 11 C_STANDARD_REQUIRED YES C_EXTENSIONS NO POSITION_INDEPENDENT_CODE YES)
if(UNIX)
    target_link_libraries(wings PUBLIC m)
endif()

if(PROJECT_IS_TOP_LEVEL)
    enable_testing()
    add_subdirectory(tests)
endif()
