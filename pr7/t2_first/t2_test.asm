; Тесты задания 2: 16 проверок, возвращается число пройденных.
%include "abi.inc"

extern mul10
extern low32
extern sext32
extern poly

section .text

FUNC test_checksum
    push rbx
    xor ebx, ebx

    mov rdi, 7
    call mul10
    cmp rax, 70
    jne .c1
    inc ebx
.c1:
    mov rdi, -3
    call mul10
    cmp rax, -30
    jne .c2
    inc ebx
.c2:
    mov rdi, 0
    call mul10
    cmp rax, 0
    jne .c3
    inc ebx
.c3:
    mov rdi, 0x123456789ABCDEF0
    call low32
    cmp eax, 0x9ABCDEF0
    jne .c4
    inc ebx
.c4:
    mov rdi, -1
    call low32
    cmp eax, 0xFFFFFFFF
    jne .c5
    inc ebx
.c5:
    mov rdi, 0
    call low32
    cmp rax, 0
    jne .c6
    inc ebx
.c6:
    mov rdi, -1
    call sext32
    cmp rax, -1
    jne .c7
    inc ebx
.c7:
    mov rdi, 0x80000000
    call sext32
    cmp rax, -2147483648
    jne .c8
    inc ebx
.c8:
    mov rdi, 0x7FFFFFFF
    call sext32
    cmp rax, 2147483647
    jne .c9
    inc ebx
.c9:
    mov rdi, 2
    call poly
    cmp rax, 9
    jne .c10
    inc ebx
.c10:
    mov rdi, 0
    call poly
    cmp rax, 7
    jne .c11
    inc ebx
.c11:
    mov rdi, 1
    call poly
    cmp rax, 5
    jne .c12
    inc ebx
.c12:
    mov rdi, -1
    call poly
    cmp rax, 15
    jne .c13
    inc ebx
.c13:
    mov rdi, 10
    call poly
    cmp rax, 257
    jne .c14
    inc ebx
.c14:
    mov rdi, -4
    call poly
    cmp rax, 75
    jne .c15
    inc ebx
.c15:
    mov rdi, 3
    call poly
    cmp rax, 19
    jne .c16
    inc ebx
.c16:
    mov rax, rbx
    pop rbx
    ret
