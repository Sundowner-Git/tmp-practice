; Вариант 1: hash_v — djb2. h = 5381; h = h*33 + c.
%include "abi.inc"

section .text

FUNC hash_v
    mov eax, 5381
    xor ecx, ecx
.loop:
    cmp rcx, ARG2
    jae .done
    movzx r9d, byte [ARG1 + rcx]
    imul eax, eax, 33
    add eax, r9d
    inc rcx
    jmp .loop
.done:
    ret
