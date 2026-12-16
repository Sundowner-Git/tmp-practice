; Вариант 1: poly(x) = 3x^2 - 5x + 7 по схеме Горнера.
%include "abi.inc"

POLY_A equ 3
POLY_B equ -5
POLY_C equ 7

section .text

FUNC poly
    imul rax, ARG1, POLY_A        ; rax = 3x
    add rax, POLY_B               ; rax = 3x - 5
    imul rax, ARG1                ; rax = 3x^2 - 5x
    add rax, POLY_C               ; rax = 3x^2 - 5x + 7
    ret
