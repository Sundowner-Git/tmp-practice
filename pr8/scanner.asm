; scanner.asm — сигнатурный сканер, NASM, x86-64 Linux
default rel

global find_sig, count_sig, scan_file, scan_dir, last_count
extern report_result

; Номера системных вызовов Linux x86-64
SYS_READ       equ 0
SYS_OPEN       equ 2
SYS_CLOSE      equ 3
SYS_GETDENTS64 equ 217

; Флаги open
O_RDONLY       equ 0
O_DIRECTORY    equ 0x10000

; Поля структуры linux_dirent64
D_RECLEN       equ 16
D_TYPE         equ 18
D_NAME         equ 19
DT_REG         equ 8
DT_DIR         equ 4

; Размеры буферов
BUF_SIZE       equ 4*1024*1024 ; 4 МиБ на содержимое файла
DIR_BUF_SIZE   equ 4096
PATH_BUF_SIZE  equ 4096

section .bss
alignb 16
file_buf:      resb BUF_SIZE
dir_buf:       resb DIR_BUF_SIZE
path_buf:      resb PATH_BUF_SIZE
prefix_len:    resq 1

section .data
last_count: dq 0

section .text

; rdi = buf, rsi = len, rdx = sig, rcx = siglen
; возврат: rax = смещение первого вхождения или -1
find_sig:
    test rcx, rcx
    jz .not_found
    cmp rsi, rcx
    jb .not_found

    mov r8, rsi
    sub r8, rcx
    xor r9, r9

.outer:
    cmp r9, r8
    ja .not_found

    lea r11, [rdi + r9]
    xor r10, r10

.inner:
    mov al, [r11 + r10]
    cmp al, [rdx + r10]
    jne .next
    inc r10
    cmp r10, rcx
    jb .inner
    mov rax, r9
    ret

.next:
    inc r9
    jmp .outer

.not_found:
    mov rax, -1
    ret

; rdi = buf, rsi = len, rdx = sig, rcx = siglen
; возврат: rax = число вхождений (перекрывающиеся считаются)
count_sig:
    test rcx, rcx
    jz .none
    cmp rsi, rcx
    jb .none
    mov r8, rsi
    sub r8, rcx
    xor r9, r9
    xor eax, eax
.outer:
    cmp r9, r8
    ja .done
    lea r11, [rdi + r9]
    xor r10, r10
.inner:
    movzx esi, byte [r11 + r10]
    cmp sil, [rdx + r10]
    jne .next
    inc r10
    cmp r10, rcx
    jb .inner
    inc eax
.next:
    inc r9
    jmp .outer
.done:
    ret
.none:
    xor eax, eax
    ret

; rdi = path, rsi = sig, rdx = siglen
; возврат: смещение, -1 (не найдено) или -2 (ошибка)
scan_file:
    push rbx
    push r12
    push r13
    push r14
    sub rsp, 8

    mov r12, rsi
    mov r13, rdx

    ; fd = open(path, O_RDONLY)
    mov eax, SYS_OPEN
    mov esi, O_RDONLY
    xor edx, edx
    syscall
    test rax, rax
    js .error
    mov rbx, rax
    xor r14, r14

.read_loop:
    mov rdx, BUF_SIZE
    sub rdx, r14
    jz .read_done
    xor eax, eax
    mov rdi, rbx
    lea rsi, [file_buf]
    add rsi, r14
    syscall
    test rax, rax
    js .error_close
    jz .read_done
    add r14, rax
    jmp .read_loop

.read_done:
    mov eax, SYS_CLOSE
    mov rdi, rbx
    syscall

    lea rdi, [file_buf]
    mov rsi, r14
    mov rdx, r12
    mov rcx, r13
    call find_sig
    mov [rsp], rax
    lea rdi, [file_buf]
    mov rsi, r14
    mov rdx, r12
    mov rcx, r13
    call count_sig
    mov [last_count], rax
    mov rax, [rsp]
    jmp .exit

.error_close:
    mov eax, SYS_CLOSE
    mov rdi, rbx
    syscall

.error:
    mov rax, -2

.exit:
    add rsp, 8
    pop r14
    pop r13
    pop r12
    pop rbx
    ret

; rdi = dirpath, rsi = sig, rdx = siglen
; возврат: число заражённых файлов или -1 при ошибке
; обход рекурсивный: путь и счётчик префикса лежат в стеке своего уровня
scan_dir:
    push rbx
    push rbp
    push r12
    push r13
    push r14
    push r15
    sub rsp, PATH_BUF_SIZE + DIR_BUF_SIZE + 24

    mov r12, rsi
    mov r13, rdx
    xor r15, r15

    mov r8, rsp
    xor ecx, ecx
.copy_dir:
    mov al, [rdi + rcx]
    mov [r8 + rcx], al
    test al, al
    jz .copy_dir_done
    inc rcx
    cmp rcx, PATH_BUF_SIZE - 256
    jb .copy_dir
    jmp .fail

.copy_dir_done:
    test rcx, rcx
    jz .add_slash
    cmp byte [r8 + rcx - 1], '/'
    je .slash_ok
.add_slash:
    mov byte [r8 + rcx], '/'
    inc rcx
.slash_ok:
    mov [rsp + PATH_BUF_SIZE + DIR_BUF_SIZE], rcx

    mov eax, SYS_OPEN
    mov esi, O_RDONLY | O_DIRECTORY
    xor edx, edx
    syscall
    test rax, rax
    js .fail
    mov rbx, rax

.read_dir:
    mov eax, SYS_GETDENTS64
    mov rdi, rbx
    lea rsi, [rsp + PATH_BUF_SIZE]
    mov edx, DIR_BUF_SIZE
    syscall
    test rax, rax
    js .fail_close
    jz .done
    mov rbp, rax
    xor r14, r14

.next_entry:
    cmp r14, rbp
    jae .read_dir
    lea r8, [rsp + PATH_BUF_SIZE]
    add r8, r14
    mov al, [r8 + D_TYPE]
    cmp al, DT_REG
    je .regular
    cmp al, DT_DIR
    je .directory
    jmp .advance

.regular:
    lea rsi, [r8 + D_NAME]
    lea rdi, [rsp]
    add rdi, [rsp + PATH_BUF_SIZE + DIR_BUF_SIZE]
.copy_name:
    mov al, [rsi]
    mov [rdi], al
    inc rsi
    inc rdi
    test al, al
    jnz .copy_name

    lea rdi, [rsp]
    mov rsi, r12
    mov rdx, r13
    call scan_file
    mov [rsp + PATH_BUF_SIZE + DIR_BUF_SIZE + 8], rax
    test rax, rax
    js .report
    inc r15
.report:
    lea rdi, [rsp]
    mov rsi, [rsp + PATH_BUF_SIZE + DIR_BUF_SIZE + 8]
    call report_result wrt ..plt
    jmp .advance

.directory:
    lea rsi, [r8 + D_NAME]
    cmp byte [rsi], '.'
    jne .dir_ok
    cmp byte [rsi + 1], 0
    je .advance
    cmp byte [rsi + 1], '.'
    jne .dir_ok
    cmp byte [rsi + 2], 0
    je .advance
.dir_ok:
    lea rdi, [rsp]
    add rdi, [rsp + PATH_BUF_SIZE + DIR_BUF_SIZE]
.copy_dname:
    mov al, [rsi]
    mov [rdi], al
    inc rsi
    inc rdi
    test al, al
    jnz .copy_dname

    lea rdi, [rsp]
    mov rsi, r12
    mov rdx, r13
    call scan_dir
    test rax, rax
    js .advance
    add r15, rax
    jmp .advance

.advance:
    lea r8, [rsp + PATH_BUF_SIZE]
    movzx eax, word [r8 + r14 + D_RECLEN]
    add r14, rax
    jmp .next_entry

.done:
    mov eax, SYS_CLOSE
    mov rdi, rbx
    syscall
    mov rax, r15
    jmp .exit

.fail_close:
    mov eax, SYS_CLOSE
    mov rdi, rbx
    syscall
.fail:
    mov rax, -1

.exit:
    add rsp, PATH_BUF_SIZE + DIR_BUF_SIZE + 24
    pop r15
    pop r14
    pop r13
    pop r12
    pop rbp
    pop rbx
    ret

section .note.GNU-stack noalloc noexec nowrite progbits