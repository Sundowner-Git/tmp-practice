; Тесты задания 4: 16 проверок.
default rel
%include "abi.inc"

extern my_strlen
extern xor_buf
extern to_hex
extern count_byte

section .data
s0: db 0
s1: db "a", 0
s5: db "hello", 0
s11: db "hello world", 0
str_sp: db " ", 0
s64: times 64 db "x"
s64z: db 0
str_a: db "aaab", 0
buf: db 1, 2, 3
raw: db 0x00, 0xAB, 0x0F, 0xFF
hexout: times 16 db 0

section .text

%macro SLEN 2
    lea rdi, [%1]
    call my_strlen
    cmp rax, %2
    jne %%b
    inc ebx
%%b:
%endmacro

%macro HEXC 3
    lea rdi, [%1]
    mov rsi, %2
    lea rdx, [hexout]
    call to_hex
    lea rcx, [%3]
    lea rdx, [hexout]
%%cmp:
    mov al, [rcx]
    cmp al, [rdx]
    jne %%b
    test al, al
    jz %%ok
    inc rcx
    inc rdx
    jmp %%cmp
%%ok:
    inc ebx
%%b:
%endmacro

FUNC test_checksum
    push rbx
    xor ebx, ebx

    SLEN s0, 0
    SLEN s1, 1
    SLEN s5, 5
    SLEN s11, 11
    SLEN str_sp, 1
    SLEN s64, 64

    lea rdi, [buf]
    mov esi, 3
    mov edx, 0xFF
    call xor_buf
    cmp byte [buf], 0xFE
    jne .x1
    inc ebx
.x1:
    cmp byte [buf + 2], 0xFC
    jne .x2
    inc ebx
.x2:
    lea rdi, [buf]
    mov esi, 3
    mov edx, 0xFF
    call xor_buf
    cmp byte [buf], 1
    jne .x3
    inc ebx
.x3:
    lea rdi, [buf]
    mov esi, 3
    xor edx, edx
    call xor_buf
    cmp byte [buf], 1
    jne .x4
    inc ebx
.x4:

    HEXC raw, 1, hex_00
    HEXC raw + 1, 1, hex_ab
    HEXC raw + 2, 1, hex_0f
    HEXC raw + 3, 1, hex_ff

    lea rdi, [str_a]
    mov esi, 4
    mov edx, 'a'
    call count_byte
    cmp rax, 3
    jne .k1
    inc ebx
.k1:
    lea rdi, [str_a]
    mov esi, 4
    mov edx, 'z'
    call count_byte
    test rax, rax
    jnz .k2
    inc ebx
.k2:
    lea rdi, [str_a]
    xor esi, esi
    mov edx, 'a'
    call count_byte
    test rax, rax
    jnz .k3
    inc ebx
.k3:

    mov rax, rbx
    pop rbx
    ret

section .rodata
hex_00: db "00", 0
hex_ab: db "AB", 0
hex_0f: db "0F", 0
hex_ff: db "FF", 0
