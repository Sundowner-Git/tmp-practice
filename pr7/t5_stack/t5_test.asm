; Тесты задания 5: 18 проверок.
default rel
%include "abi.inc"

extern apply_sum
extern check_integrity
extern hash_v
extern fnv1a_ref
extern djb2_ref

section .data
arr: dd 1, 2, 3
arr2: dd -1, 5
arr3: dd 0, 0
arr4: dd 10
arr5: dd 7, -7, 7
s_abc: db "abc"
s_hello: db "hello"
s_fox: db "The quick brown fox"
s_z: db "z"
s_a: db "a"
byte0: db 0
res: dq 0

section .text

FUNC triple
    movsxd rax, ARG1d
    imul rax, rax, 3
    ret

FUNC negate
    movsxd rax, ARG1d
    neg rax
    ret

%macro SUMP 4
    lea rdi, [%1]
    mov rsi, %2
    lea rdx, [%3]
    call apply_sum
    mov rcx, %4
    cmp rax, rcx
    jne %%b
    inc ebx
%%b:
%endmacro

%macro INTG 4
    lea rdi, [%1]
    mov rsi, %2
    mov edx, %3
    call check_integrity
    cmp eax, %4
    jne %%b
    inc ebx
%%b:
%endmacro

%macro HASHV 2
    lea rdi, [%1]
    mov rsi, %2
    call hash_v
    mov r8, rax
    lea rdi, [%1]
    mov rsi, %2
    call djb2_ref
    cmp r8d, eax
    jne %%b
    inc ebx
%%b:
%endmacro

FUNC test_checksum
    push rbx
    xor ebx, ebx
    sub rsp, 32

    SUMP arr, 3, triple, 18
    SUMP arr, 0, triple, 0
    SUMP arr2, 2, negate, -4
    SUMP arr3, 2, triple, 0
    SUMP arr4, 1, triple, 30
    SUMP arr5, 3, triple, 21

    lea rdi, [s_abc]
    mov esi, 3
    call fnv1a_ref
    mov [res], rax
    INTG s_abc, 3, dword [res], 1
    INTG s_abc, 3, 12345, 0
    lea rdi, [s_hello]
    xor esi, esi
    call fnv1a_ref
    mov [res], rax
    INTG s_hello, 0, dword [res], 1
    lea rdi, [s_hello]
    mov esi, 5
    call fnv1a_ref
    mov [res], rax
    INTG s_hello, 5, dword [res], 1
    INTG s_hello, 5, 7, 0
    lea rdi, [byte0]
    mov esi, 1
    call fnv1a_ref
    mov [res], rax
    INTG byte0, 1, dword [res], 1

    lea rdi, [s_hello]
    xor esi, esi
    call hash_v
    cmp eax, 5381
    jne .h1
    inc ebx
.h1:
    lea rdi, [s_a]
    mov esi, 1
    call hash_v
    cmp eax, 177670
    jne .h2
    inc ebx
.h2:
    lea rdi, [s_abc]
    mov esi, 3
    call hash_v
    cmp eax, 193485963
    jne .h3
    inc ebx
.h3:
    lea rdi, [s_z]
    mov esi, 1
    call hash_v
    cmp eax, 177695
    jne .h4
    inc ebx
.h4:
    HASHV s_hello, 5
    HASHV s_fox, 19

    add rsp, 32
    mov rax, rbx
    pop rbx
    ret
