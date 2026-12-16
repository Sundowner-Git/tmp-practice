; Задание 3. Флаги, ветвления, cmov.
%include "abi.inc"

section .text

; int64_t max3(a, b, c) — наибольшее из трёх.
FUNC max3
    mov rax, ARG1
    cmp ARG2, rax
    cmovg rax, ARG2
    cmp ARG3, rax
    cmovg rax, ARG3
    ret

; uint64_t gcd(a, b) — алгоритм Евклида, деление без знака.
FUNC gcd
    mov rax, ARG1
    mov rcx, ARG2
.loop:
    test rcx, rcx
    jz .done
    xor edx, edx
    div rcx
    mov rax, rcx
    mov rcx, rdx
    jmp .loop
.done:
    ret

; int checked_add(a, b, *out) — 1 при успехе, 0 при переполнении.
FUNC checked_add
    mov rax, ARG1
    add rax, ARG2
    jo .overflow
    mov [ARG3], rax
    mov eax, 1
    ret
.overflow:
    xor eax, eax
    ret
