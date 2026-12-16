; Задание 2. Первые функции: mul10, low32, sext32.
%include "abi.inc"

section .text

; int64_t mul10(int64_t x) — 10x без imul.
FUNC mul10
    lea rax, [ARG1 + ARG1*4]      ; rax = 5x
    add rax, rax                  ; rax = 10x
    ret

; uint64_t low32(uint64_t x) — младшие 32 бита, старшие нули.
FUNC low32
    mov eax, ARG1d                ; запись в eax обнуляет старшие 32 бита
    ret

; int64_t sext32(int32_t x) — расширение со знаком.
FUNC sext32
    movsxd rax, ARG1d
    ret
