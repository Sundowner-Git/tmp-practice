; Вариант 1: t3_var(n) = n!; при переполнении вернуть 0.
; Алгоритм: rax = 1, rcx = n; mul rcx; CF = 1, если старшая половина не 0.
%include "abi.inc"

section .text

FUNC t3_var
    mov rax, 1
    mov rcx, ARG1
    test rcx, rcx
    jz .done
.loop:
    mul rcx
    jc .overflow
    dec rcx
    jnz .loop
.done:
    ret
.overflow:
    xor eax, eax
    ret
