; Задание 5. Вызовы, сохранение регистров, выравнивание стека.
%include "abi.inc"

section .text

; int64_t apply_sum(const int32_t* a, size_t n, int64_t (*f)(int32_t))
; Перед каждым call RSP кратен 16: push rbp + 5 callee-saved + 8 = 56 байт.
FUNC apply_sum
    push rbp
    mov rbp, rsp
    push rbx
    push r12
    push r13
    push r14
    push r15
    sub rsp, 8 + SHADOW
    mov r12, ARG1
    mov r13, ARG2
    mov r14, ARG3
    xor ebx, ebx
    xor r15d, r15d
.loop:
    cmp rbx, r13
    jae .done
    mov edi, [r12 + rbx*4]
    call r14
    add r15, rax
    inc rbx
    jmp .loop
.done:
    mov rax, r15
    add rsp, 8 + SHADOW
    pop r15
    pop r14
    pop r13
    pop r12
    pop rbx
    pop rbp
    ret

; int check_integrity(const uint8_t* p, size_t n, uint32_t expected)
; FNV-1a: h = 2166136261; h ^= c; h *= 16777619.
FUNC check_integrity
    mov r9d, 2166136261
    xor ecx, ecx
.loop:
    cmp rcx, ARG2
    jae .done
    movzx eax, byte [ARG1 + rcx]
    xor r9d, eax
    imul r9d, r9d, 16777619
    inc rcx
    jmp .loop
.done:
    xor eax, eax
    cmp r9d, ARG3d
    jne .ret
    mov eax, 1
.ret:
    ret

; int64_t fact_rec(int64_t n) — рекурсивный факториал для схемы стека.
FUNC fact_rec
    push rbp
    mov rbp, rsp
    push rbx
    sub rsp, 8
    cmp ARG1, 1
    ja .rec
    mov eax, 1
    jmp .out
.rec:
    mov rbx, ARG1
    dec rdi
    call fact_rec
    imul rax, rbx
.out:
    add rsp, 8
    pop rbx
    pop rbp
    ret
