; Задание 4. Работа с памятью: длина строки, xor по буферу, hex.
%include "abi.inc"

section .rodata
hex_digits: db "0123456789ABCDEF"

section .text

; size_t my_strlen(const char* s) — длина без завершающего нуля.
FUNC my_strlen
    xor eax, eax
.loop:
    cmp byte [ARG1 + rax], 0
    je .done
    inc rax
    jmp .loop
.done:
    ret

; void xor_buf(uint8_t* buf, size_t n, uint8_t key)
FUNC xor_buf
    xor ecx, ecx
.loop:
    cmp rcx, ARG2
    jae .done
    mov al, [ARG1 + rcx]
    xor al, ARG3b
    mov [ARG1 + rcx], al
    inc rcx
    jmp .loop
.done:
    ret

; void to_hex(const uint8_t* src, size_t n, char* dst) — две цифры на байт.
FUNC to_hex
    mov r10, ARG3
    lea r11, [rel hex_digits]
    xor ecx, ecx
.loop:
    cmp rcx, ARG2
    jae .done
    movzx eax, byte [ARG1 + rcx]
    mov r9d, eax
    shr eax, 4
    and r9d, 15
    mov al, [r11 + rax]
    mov [r10 + rcx*2], al
    mov r9b, [r11 + r9]
    mov [r10 + rcx*2 + 1], r9b
    inc rcx
    jmp .loop
.done:
    mov byte [r10 + rcx*2], 0
    ret
