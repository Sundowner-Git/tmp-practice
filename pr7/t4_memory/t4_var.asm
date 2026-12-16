; Вариант 1: count_byte(p, n, b) — сколько из первых n байтов равны b.
%include "abi.inc"

section .text

FUNC count_byte
    xor eax, eax
    xor ecx, ecx
.loop:
    cmp rcx, ARG2
    jae .done
    mov r9b, [ARG1 + rcx]
    cmp r9b, ARG3b
    jne .next
    inc rax
.next:
    inc rcx
    jmp .loop
.done:
    ret
