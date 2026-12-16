cmake_minimum_required(VERSION 3.20)
project(sigscan CXX)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

include(FetchContent)
FetchContent_Declare(miniz
  GIT_REPOSITORY https://github.com/richgel999/miniz.git
  GIT_TAG 3.1.2)
FetchContent_MakeAvailable(miniz)

add_executable(sigscan src/main.cpp src/search.cpp src/scanner.cpp)
target_include_directories(sigscan PRIVATE src)
target_link_libraries(sigscan PRIVATE miniz)
target_compile_options(sigscan PRIVATE -Wall -Wextra -Wpedantic)
