#!/usr/bin/env python3
"""Отчёт по ЛР «Сканер сигнатур на ассемблере», вариант 1."""
import json
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "ReportBuilder"))
from reportbuilder import model, validate          # noqa: E402
from reportbuilder.docx_builder import ReportBuilder  # noqa: E402

OUT = Path(__file__).resolve().parent
REPO = OUT / "repo"

def src(rel):
    return (REPO / rel).read_text(encoding="utf-8").replace("\r\n", "\n").strip("\n")

def res(name):
    return (REPO / "results" / name).read_text(encoding="utf-8").strip("\n")

def _id():
    return uuid.uuid4().hex[:10]

def text(t):
    return {"id": _id(), "type": "text", "text": t}

def code(caption, label, body):
    return {"id": _id(), "type": "code", "caption": caption, "label": label,
            "code": body, "line_numbers": True, "start_line": 1,
            "frame": "lines", "font_size": 0}

def table(caption, label, header, rows):
    return {"id": _id(), "type": "table", "caption": caption, "label": label,
            "header": header, "font_size": 0, "rows": rows}

def sec(title, blocks, kind="normal"):
    return {"id": _id(), "title": title, "kind": kind, "blocks": blocks}

def task(number, title, short, sections):
    return {"id": _id(), "number": number, "title": title, "short": short,
            "status": "выполнено", "status_note": "", "sections": sections}

t1 = task("1", "Подготовка рабочего места", "Сборка проекта C + NASM", [
    sec("Постановка", [text(
        "Собрать проект из C и NASM в Linux: gcc, cmake, nasm, gdb. Проверить, "
        "что объектные файлы компонуются вместе и программа запускается.")]),
    sec("Решение", [
        text("CMake включает язык ASM_NASM с форматом elf64 и передаёт NASM ключи "
             "отладочной информации -g -F dwarf, чтобы точки останова ставились "
             "прямо в .asm."),
        code("CMakeLists.txt", "cmake", src("CMakeLists.txt")),
        code("Сборка", "build", "$ cmake -S . -B build\n$ cmake --build build -j\n"
                                 "[100%] Built target sigscanasm"),
    ]),
    sec("Результат", [text("Сборка проходит без предупреждений, бинарник "
                           "build/sigscanasm создаётся.")]),
    sec("Проверка", [text(
        "Точка останова в find_sig срабатывает, значит отладочная информация "
        "читается GDB и символы не потеряны при компоновке.")]),
])

t2 = task("2", "Поиск сигнатуры в буфере", "find_sig", [
    sec("Постановка", [text(
        "Написать find_sig(buf, len, sig, siglen): вернуть смещение первого "
        "вхождения или −1. Сигнатура варианта 1 — CA BA BE 00 FE 01.")]),
    sec("Решение", [
        text("Внешний цикл перебирает смещения от 0 до len − siglen включительно, "
             "внутренний сравнивает байты и выходит на первом несовпадении. "
             "Сигнатура содержит 0x00, поэтому сравнение идёт по байтам, а не "
             "строками."),
        code("find_sig (scanner.asm)", "find", src("src/scanner.asm").split("find_sig:")[1].split("; rdi = buf, rsi = len, rdx = sig, rcx = siglen\n; возврат: rax = число")[0].join(["find_sig:", ""])),
    ]),
    sec("Результат", [code("Отладчик на входе find_sig", "gdb", res("gdb.txt"))]),
    sec("Проверка", [text(
        "В отладчике rdi — буфер, rsi = 5106 — длина, rdx указывает на SIGNATURE "
        "с байтами CA BA BE 00 FE 01, rcx = 6. На файле infected.bin функция "
        "возвращает 0x1388, что совпадает со смещением вставки в тестовых данных.")]),
])

t3 = task("3", "Проверка файла", "scan_file", [
    sec("Постановка", [text(
        "Написать scan_file(path, sig, siglen): открыть файл через syscall open, "
        "прочитать содержимое, вызвать find_sig, закрыть дескриптор. Вернуть "
        "смещение, −1 или −2 при ошибке.")]),
    sec("Решение", [
        text("Файл читается в статический буфер до исчерпания или заполнения. "
             "Дескриптор закрывается на всех путях, включая ошибку чтения. "
             "Коды −1 и −2 различают «чисто» и «не прочитан»."),
        code("scan_file (scanner.asm)", "scanf", src("src/scanner.asm").split("scan_file:")[1].split("; rdi = dirpath")[0].join(["scan_file:", ""])),
    ]),
    sec("Результат", [code("Файл без сигнатуры", "part", res("partial.txt")),
                      code("Файл с двумя вхождениями", "twice", res("twice.txt"))]),
    sec("Проверка", [text(
        "partial.bin (5 байт из 6) остаётся чистым, twice.bin даёт смещение 0 и "
        "два вхождения. Файл без прав даёт код −2 и строку [error].")]),
])

t4 = task("4", "Обход каталога", "scan_dir с рекурсией", [
    sec("Постановка", [text(
        "Написать scan_dir(dir, sig, siglen): обойти каталог, проверить каждый "
        "обычный файл, вернуть число заражённых. Дополнительно — рекурсивный "
        "обход подкаталогов.")]),
    sec("Решение", [
        text("Каталог читается через getdents64. Путь, буфер каталога, счётчик "
             "префикса и результат хранятся в стеке своего уровня, поэтому "
             "рекурсивный вызов не затирает данные родителя. Записи «.» и «..» "
             "пропускаются."),
        code("scan_dir (scanner.asm)", "scand", src("src/scanner.asm").split("scan_dir:")[1].split("section .note")[0].join(["scan_dir:", ""])),
    ]),
    sec("Результат", [code("Обход каталога testdata", "dir", res("scan_dir.txt"))]),
    sec("Проверка", [text(
        "Найдены все пять заражённых файлов, включая sub/hidden.bin на втором "
        "уровне. Чистые файлы и обрезанная сигнатура не дают срабатываний, файл "
        "без прав попадает в [error] и не считается заражённым.")]),
])

t5 = task("5", "Подсчёт вхождений", "count_sig", [
    sec("Постановка", [text(
        "Повышенная часть: функция count_sig считает все вхождения сигнатуры в "
        "буфере, включая перекрывающиеся.")]),
    sec("Решение", [
        text("Алгоритм повторяет find_sig, но после совпадения увеличивает "
             "смещение на один байт, а не на длину сигнатуры, поэтому "
             "перекрывающиеся вхождения считаются."),
        code("count_sig (scanner.asm)", "count", src("src/scanner.asm").split("count_sig:")[1].split("; rdi = path")[0].join(["count_sig:", ""])),
    ]),
    sec("Результат", [text("twice.bin даёт 2 вхождения, exact.bin — 1, "
                           "infected.bin — 1.")]),
    sec("Проверка", [text(
        "Число вхождений выводится рядом со смещением, что видно в результате "
        "задания 3. Для файла с двумя копиями подряд счётчик равен двум.")]),
])

t6 = task("6", "Сводная проверка", "Ожидаемые и полученные результаты", [
    sec("Постановка", [text(
        "Свести ожидаемое и полученное по каждому тестовому файлу и убедиться, "
        "что расхождений нет.")]),
    sec("Решение", [table("Ожидаемые и полученные результаты", "tab1",
                          ["Файл", "Ожидаемо", "Получено"],
                          [["clean.txt", "чисто", "чисто"],
                           ["random.bin", "чисто", "чисто"],
                           ["empty.bin", "чисто", "чисто"],
                           ["partial.bin", "чисто", "чисто"],
                           ["exact.bin", "найдено, 0x0", "найдено, 0x0"],
                           ["infected.bin", "найдено, 0x1388", "найдено, 0x1388"],
                           ["tricky.bin", "найдено, 0x4", "найдено, 0x4"],
                           ["twice.bin", "найдено, 0x0, 2 вхождения", "найдено, 0x0, 2 вхождения"],
                           ["noaccess.bin", "ошибка", "ошибка"],
                           ["sub/hidden.bin", "найдено, 0x0", "найдено, 0x0"],
                           ["Всего заражённых", "5", "5"]])]),
    sec("Результат", [text("Расхождений нет.")]),
    sec("Проверка", [text(
        "Итоговый счётчик совпал с ожидаемым, код возврата 0. tricky.bin с "
        "двумя байтами сигнатуры перед полной копией не даёт ложного "
        "срабатывания на префиксе.")]),
])

questions = [
    ("Почему сигнатуру ищут по байтам, а не по строке?",
     "Она содержит 0x00, и строковые функции остановились бы на нём. Байтовое "
     "сравнение не зависит от содержимого."),
    ("Зачем при обходе проверяется d_type?",
     "Чтобы отличить обычный файл от каталога и спецфайла: открывать каталог как "
     "файл и читать его бессмысленно."),
    ("Почему путь и буфер каталога лежат в стеке, а не в .bss?",
     "При рекурсии глобальный буфер затрёт данные родительского уровня, и обход "
     "продолжится по чужим записям."),
    ("Что произойдёт, если не закрывать дескриптор на пути ошибки?",
     "Утечка дескрипторов: на большом дереве процесс упрётся в лимит и перестанет "
     "открывать файлы."),
]
t6["sections"].append({"id": _id(), "title": "Ответы на контрольные вопросы",
                       "kind": "questions", "blocks": [],
                       "qa": [{"q": q, "a": a} for q, a in questions]})

report = {
    "format": 1,
    "profile": {
        "student_name": "Сарпов Н. И.", "group": "МД-7", "course": "1",
        "teacher_position": "Старший преподаватель", "teacher_name": "Тян А. В.",
        "institute": "Институт информационных технологий и автоматизации",
        "department": "Интеллектуальных систем и защиты информации",
        "specialty": "10.03.01 Информационная безопасность",
        "city": "Санкт-Петербург",
    },
    "work": {
        "kind": "лабораторной",
        "discipline": "Технологии и методы программирования",
        "number": "8",
        "title": "Сканер сигнатур на ассемблере: системные вызовы и обход каталога",
        "variant": "1", "year": "2026",
        "goal": "Реализовать на NASM поиск байтовой сигнатуры и обход каталога "
                "через системные вызовы Linux, собрав проект из C и ассемблера.",
        "tasks_ref": "[1, с. 173–186]",
        "variant_task": "Вариант 1: сигнатура CA BA BE 00 FE 01.",
        "variant_blocks": [],
    },
    "tools": {"enabled": True, "intro": "Работа выполнена на Linux x86-64.",
              "rows": [["Linux", "7.3.8-zen1-1-zen", "операционная система"],
                       ["GNU gcc", "16.2.0", "компилятор C"],
                       ["NASM", "3.02", "ассемблер"],
                       ["CMake", "4.1.0", "сборка"],
                       ["GDB", "18.1", "отладчик"]],
              "blocks": []},
    "solution": {"repo_url": "https://github.com/Sundowner-Git/tmp-practice/",
                 "repo_folder": "pr8", "summary_table": True,
                 "summary_pages": True, "blocks": []},
    "tasks": [t1, t2, t3, t4, t5, t6],
    "conclusion": [text(
        "Цель достигнута: сканер находит сигнатуру во всех файлах дерева, включая "
        "вложенный каталог, и корректно различает чисто, найдено и ошибку чтения. "
        "Основные трудности — общий буфер каталога при рекурсии и различение "
        "типов записей; обе решены переносом буфера в стек и проверкой d_type. "
        "Совпадение с таблицей ожидаемых результатов полное.")],
    "sources": [
        "Технологии и методы программирования. Сборник практических работ. — "
        "Санкт-Петербург : СПбГУПТД, 2026. — 208 с.",
        "NASM Manual. — URL: https://www.nasm.us/doc/ (дата обращения: 17.12.2026).",
        "Linux man-pages: getdents, open, read. — URL: https://man7.org/linux/man-pages/ "
        "(дата обращения: 17.12.2026).",
    ],
    "appendices": [],
    "options": {"font_size": 14, "line_spacing": 1.5, "code_font_size": 10,
                "table_font_size": 12, "toc": True, "title_template": ""},
}

model.normalize(report)
print("validate:", validate.check(report))
target = OUT / "ЛР8_Сканер_сигнатур_вариант_1"
target.with_suffix(".otchet").write_text(
    json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
ReportBuilder.build(report, str(target.with_suffix(".docx")))
print("saved:", target.with_suffix(".docx"))
