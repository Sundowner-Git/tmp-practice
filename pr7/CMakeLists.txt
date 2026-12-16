cmake_minimum_required(VERSION 3.20)
project(asm_pract CXX)
enable_language(ASM_NASM)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
add_compile_options(-O0 -g -Wall -Wextra -Wpedantic)

set(NASM_ARGS "-f elf64 -g -F dwarf -I${CMAKE_SOURCE_DIR}/common -DVARIANT=1")

add_executable(t1 t1_disasm/main.cpp)

add_executable(t2 t2_first/t2.asm t2_first/t2_var.asm t2_first/t2_test.asm t2_first/main.cpp)
target_include_directories(t2 PRIVATE common)
set_source_files_properties(t2_first/t2.asm t2_first/t2_var.asm t2_first/t2_test.asm
  PROPERTIES COMPILE_FLAGS "${NASM_ARGS}")

add_executable(t3 t3_branch/t3.asm t3_branch/t3_var.asm t3_branch/t3_test.asm t3_branch/main.cpp)
target_include_directories(t3 PRIVATE common)
set_source_files_properties(t3_branch/t3.asm t3_branch/t3_var.asm t3_branch/t3_test.asm
  PROPERTIES COMPILE_FLAGS "${NASM_ARGS}")

add_executable(t4 t4_memory/t4.asm t4_memory/t4_var.asm t4_memory/t4_test.asm t4_memory/main.cpp)
target_include_directories(t4 PRIVATE common)
set_source_files_properties(t4_memory/t4.asm t4_memory/t4_var.asm t4_memory/t4_test.asm
  PROPERTIES COMPILE_FLAGS "${NASM_ARGS}")

add_executable(t5 t5_stack/t5.asm t5_stack/t5_var.asm t5_stack/t5_test.asm t5_stack/main.cpp)
target_include_directories(t5 PRIVATE common)
set_source_files_properties(t5_stack/t5.asm t5_stack/t5_var.asm t5_stack/t5_test.asm
  PROPERTIES COMPILE_FLAGS "${NASM_ARGS}")
