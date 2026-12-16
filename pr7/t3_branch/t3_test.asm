; Тесты задания 3: 35 проверок.
%include "abi.inc"

extern max3
extern gcd
extern checked_add
extern t3_var

section .text

FUNC test_checksum
    push rbx
    xor ebx, ebx
    sub rsp, 16

    ; --- max3 ---
%macro MAXC 4
    mov rdi, %1
    mov rsi, %2
    mov rdx, %3
    call max3
    cmp rax, %4
    jne %%bad
    inc ebx
%%bad:
%endmacro

    MAXC 1, 2, 3, 3
    MAXC 3, 2, 1, 3
    MAXC 2, 3, 1, 3
    MAXC -1, -2, -3, -1
    MAXC 5, 5, 5, 5
    MAXC 0, -1, 1, 1
    MAXC -5, 0, -5, 0
    MAXC 100, 99, 98, 100
    MAXC -100, -99, -98, -98
    MAXC 7, -7, 0, 7

    ; --- gcd ---
%macro GCDC 3
    mov rdi, %1
    mov rsi, %2
    call gcd
    cmp rax, %3
    jne %%bad
    inc ebx
%%bad:
%endmacro

    GCDC 48, 36, 12
    GCDC 36, 48, 12
    GCDC 1, 1, 1
    GCDC 17, 5, 1
    GCDC 100, 75, 25
    GCDC 0, 5, 5
    GCDC 5, 0, 5
    GCDC 0, 0, 0
    GCDC 270, 192, 6
    GCDC 1000000, 1000000, 1000000

    ; --- checked_add ---
%macro ADDC 4
    mov rdi, %1
    mov rsi, %2
    lea rdx, [rbp-8]
    mov qword [rbp-8], 0
    call checked_add
    cmp eax, %3
    jne %%bad
%if %3 == 1
    mov rcx, [rbp-8]
    mov r8, %4
    cmp rcx, r8
    jne %%bad
%endif
    inc ebx
%%bad:
%endmacro

    ADDC 2, 3, 1, 5
    ADDC -5, -7, 1, -12
    ADDC 9223372036854775807, 0, 1, 9223372036854775807
    ADDC 9223372036854775807, 1, 0, 0
    ADDC -9223372036854775808, -1, 0, 0
    ADDC -9223372036854775808, 0, 1, -9223372036854775808
    ADDC 0, 0, 1, 0
    ADDC -1, 1, 1, 0

    ; --- t3_var ---
%macro FACT 2
    mov rdi, %1
    call t3_var
    mov rcx, %2
    cmp rax, rcx
    jne %%bad
    inc ebx
%%bad:
%endmacro

    FACT 0, 1
    FACT 1, 1
    FACT 5, 120
    FACT 10, 3628800
    FACT 20, 2432902008176640000
    FACT 21, 0
    FACT 2, 2

    add rsp, 16
    mov rax, rbx
    pop rbx
    ret
