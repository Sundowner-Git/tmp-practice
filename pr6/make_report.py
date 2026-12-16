#!/usr/bin/env python3
"""Отчёт по ПР 6 «Динамические библиотеки», вариант 1."""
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
    return (REPO / rel).read_text(encoding="utf-8").strip("\n")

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

t1 = task("1", "Простая DLL с функцией сложения", "MathLib: сложение", [
    sec("Постановка", [text(
        "Создать DLL MathLib с экспортируемой функцией сложения двух int и "
        "клиент, который вызывает её и дополнительно читает два числа с "
        "клавиатуры. Экспорт оформляется через макрос API из общего заголовка "
        "Export.h.")]),
    sec("Решение", [
        text("Заголовок объявляет функцию с extern \"C\" и макросом API, который "
             "на Windows разворачивается в __declspec(dllexport) при сборке "
             "библиотеки и в __declspec(dllimport) при сборке клиента. Переполнение "
             "проверяется через checked_int: функция возвращает 0 и выставляет "
             "errno = ERANGE."),
        code("Экспортируемое объявление (MathLib.h)", "h1", src("DllPract/DllPract2/Task1/MathLib.h")),
        code("Реализация (MathLib.cpp)", "c1", src("DllPract/DllPract2/Task1/MathLib.cpp")),
        code("Клиент (main.cpp)", "m1", src("DllPract/DllPract2/Task1/main.cpp")),
        code("Проверка переполнения (Checked.h)", "chk", src("DllPract/common/Checked.h")),
    ]),
    sec("Результат", [code("Запуск", "r1", res("task1.txt"))]),
    sec("Проверка", [text(
        "Клиент получает значение из библиотеки и выводит 12 для пары 7 и 5. "
        "Переполнение отличается от обычного нуля по errno = ERANGE.")]),
])

t2 = task("2", "Библиотека арифметических операций", "MathLib: меню", [
    sec("Постановка", [text(
        "Расширить MathLib функциями вычитания, умножения, деления с плавающей "
        "точкой и остатка от деления. Клиент показывает меню, обрабатывает "
        "деление на ноль и дополнительно остаток от деления.")]),
    sec("Решение", [
        text("Целые операции возвращают результат через checked_int, деление "
             "возвращает NaN при нулевом знаменателе, остаток выставляет errno = "
             "EDOM. Клиент проверяет isnan и errno после каждого вызова."),
        code("Заголовок библиотеки (MathLib.h)", "h2", src("DllPract/DllPract2/Task2/MathLib.h")),
        code("Реализация (MathLib.cpp)", "c2", src("DllPract/DllPract2/Task2/MathLib.cpp")),
        code("Меню и обработка ошибок (main.cpp)", "m2", src("DllPract/DllPract2/Task2/main.cpp")),
    ]),
    sec("Результат", [code("Запуск", "r2", res("task2.txt"))]),
    sec("Проверка", [text(
        "Сложение 12, вычитание 2, умножение 42, деление на ноль даёт сообщение, "
        "остаток 7 % 3 = 1, остаток по нулю — сообщение об ошибке. Все ветви меню "
        "отработаны, программа не завершается аварийно.")]),
])

t3 = task("3", "Передача массива в DLL", "ArrayLib: массив", [
    sec("Постановка", [text(
        "Реализовать в ArrayLib функции суммы, минимума, максимума и среднего по "
        "указателю и размеру, дополнительно count_greater. Проверить отказ на "
        "nullptr и пустом массиве.")]),
    sec("Решение", [
        text("Каждая функция начинается с valid_array, которая при nullptr или "
             "size <= 0 выставляет errno = EINVAL. Среднее возвращает NaN, "
             "остальные — 0. Сумма считается в long long и проверяется checked_int."),
        code("Реализация (ArrayLib.cpp)", "c3", src("DllPract/DllPract2/Task3/ArrayLib.cpp")),
        code("Клиент с граничными случаями (main.cpp)", "m3", src("DllPract/DllPract2/Task3/main.cpp")),
    ]),
    sec("Результат", [code("Запуск", "r3", res("task3.txt"))]),
    sec("Проверка", [text(
        "На массиве 4, -2, 7, 10, 1 сумма 20, минимум -2, максимум 10, среднее 4, "
        "больше 3 — три элемента. Для nullptr и пустого массива errno = EINVAL, "
        "что подтверждено единицами в выводе.")]),
])

t4 = task("4", "Явная загрузка Geometry.dll", "Явная загрузка", [
    sec("Постановка", [text(
        "Загрузить Geometry.dll во время выполнения через LoadLibraryA и "
        "GetProcAddress с проверкой ошибок, освободить через FreeLibrary. "
        "Дополнительно: circle_area и меню выбора фигуры.")]),
    sec("Решение", [
        text("Загрузка инкапсулирована в SharedLibrary: конструктор вызывает "
             "LoadLibraryA, деструктор — FreeLibrary, get() — GetProcAddress с "
             "проверкой кода ошибки. Класс неперемещаемый, поэтому библиотека "
             "освобождается ровно один раз."),
        code("Обёртка загрузки (SharedLibrary.h)", "sl", src("DllPract/common/SharedLibrary.h")),
        code("Библиотека (Geometry.cpp)", "c4", src("DllPract/DllPract2/Task4/Geometry.cpp")),
        code("Клиент с меню фигур (main.cpp)", "m4", src("DllPract/DllPract2/Task4/main.cpp")),
    ]),
    sec("Результат", [code("Запуск", "r4", res("task4.txt"))]),
    sec("Проверка", [text(
        "Прямоугольник 4×5 даёт 20, круг радиуса 3 — 28.2743. Отрицательные "
        "размеры отсекаются проверкой isfinite. Ошибка загрузки выводится с кодом "
        "Windows, а не приводит к падению.")]),
])

t5 = task("5", "Мини-проект Statistics.dll", "Statistics: мини-проект", [
    sec("Постановка", [text(
        "Собрать Statistics.dll с функциями stats_sum, stats_average, "
        "stats_count_positive, stats_count_negative, stats_version. Клиент "
        "загружает её во время выполнения, обрабатывает массив из десяти и более "
        "чисел и освобождает библиотеку. В отчёт — таблица ошибок и их устранения.")]),
    sec("Решение", [
        text("Библиотека повторяет защиту из ArrayLib: valid_array на входе, сумма "
             "в long long, NaN на некорректных данных. Клиент загружает DLL по "
             "имени из аргумента или по умолчанию, берёт все пять адресов и "
             "освобождает библиотеку деструктором."),
        code("Реализация (Statistics.cpp)", "c5", src("DllPract/DllPract2/Task5/Statistics.cpp")),
        code("Клиент (main.cpp)", "m5", src("DllPract/DllPract2/Task5/main.cpp")),
    ]),
    sec("Результат", [
        code("Запуск", "r5", res("task5.txt")),
        table("Ошибки при разработке и их устранение", "tab3",
              ["№", "Ошибка", "Причина", "Устранение"],
              [["1", "undefined reference to add", "клиент не связан с библиотекой импорта", "target_link_libraries"],
               ["2", "Cannot load library, ошибка 126", "DLL лежит не рядом с exe или названа с префиксом lib", "PREFIX \"\" и вывод DLL в каталог клиента"],
               ["3", "Cannot find function, ошибка 127", "имя искажено декорированием C++", "extern \"C\" и макрос __declspec(dllexport)"],
               ["4", "libstdc++-6.dll not found", "зависимость от рантайма mingw", "линковка с -static"],
               ["5", "деление на ноль давало inf", "не проверялся результат", "возврат NaN и проверка isnan"],
               ["6", "errno не выставлялся", "флаг не сбрасывался перед вызовом", "errno = 0 в начале функции"]]),
    ]),
    sec("Проверка", [text(
        "Сумма массива 31, среднее 3.1, положительных 5, отрицательных 3, версия "
        "возвращается строкой. Библиотека освобождается без утечек, все шесть "
        "ошибок из таблицы 3 воспроизведены и устранены.")]),
])

questions = [
    ("Какие изменения нужны в проекте, чтобы из функции add сделать экспортируемую?",
     "Добавить extern \"C\", макрос API с __declspec(dllexport) в заголовке, включить "
     "заголовок в реализацию и собирать файл как SHARED-библиотеку."),
    ("Как клиент находит DLL и что произойдёт, если её переименовать?",
     "При неявной линковке — по имени из таблицы импорта рядом с exe или в PATH; при "
     "явной — по строке, переданной в LoadLibraryA. После переименования загрузка "
     "вернёт ошибку 126."),
    ("Почему имя экспортируемой функции должно быть известно клиенту и что даёт extern \"C\"?",
     "GetProcAddress ищет функцию по имени, поэтому имя — часть контракта. extern \"C\" "
     "отключает декорирование и делает имя предсказуемым."),
    ("Чем отличаются LIB и DLL? Почему DLL нельзя запустить?",
     "LIB при неявной линковке содержит таблицу импорта, а не код; код в DLL. У DLL нет "
     "точки входа main, поэтому её запускают через клиент или rundll32."),
]
t5["sections"].append({"id": _id(), "title": "Ответы на контрольные вопросы",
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
        "kind": "практической",
        "discipline": "Технологии и методы программирования",
        "number": "6",
        "title": "Динамические библиотеки: создание, экспорт функций и явная загрузка",
        "variant": "1", "year": "2026",
        "goal": "Освоить создание DLL, экспорт функций и явную загрузку библиотеки "
                "во время выполнения с обработкой ошибок.",
        "tasks_ref": "[1, с. 143–164]",
        "variant_task": "Задача 5 — мини-проект Statistics.dll, вариант 1.",
        "variant_blocks": [],
    },
    "tools": {"enabled": True,
              "intro": "Сборка выполнена кросс-компилятором, запуск — под Wine.",
              "rows": [["Linux", "7.3.8-zen1-1-zen", "операционная система"],
                       ["x86_64-w64-mingw32-g++", "16.2.0", "кросс-компилятор"],
                       ["CMake", "4.1.0", "сборка"],
                       ["Wine", "10.0", "запуск Windows-бинарников"]],
              "blocks": []},
    "solution": {"repo_url": "https://github.com/Sundowner-Git/dll-task/",
                 "repo_folder": "DllPract", "summary_table": True,
                 "summary_pages": True, "blocks": []},
    "tasks": [t1, t2, t3, t4, t5],
    "conclusion": [text(
        "Цель достигнута: собраны три библиотеки с экспортом через __declspec и две "
        "с явной загрузкой. Типовые ошибки — забытый extern \"C\", отсутствие "
        "проверки errno и кодов LoadLibrary, DLL не рядом с клиентом. Все они "
        "воспроизведены и устранены; порядок загрузки и освобождения "
        "инкапсулирован в SharedLibrary.")],
    "sources": [
        "Технологии и методы программирования. Сборник практических работ. — "
        "Санкт-Петербург : СПбГУПТД, 2026. — 208 с.",
        "cppreference.com — справочник по языку C++. — URL: "
        "https://en.cppreference.com (дата обращения: 17.12.2026).",
        "Документация Microsoft: Dynamic-Link Libraries. — URL: "
        "https://learn.microsoft.com/windows/win32/dlls/dynamic-link-libraries "
        "(дата обращения: 17.12.2026).",
    ],
    "appendices": [],
    "options": {"font_size": 14, "line_spacing": 1.5, "code_font_size": 10,
                "table_font_size": 12, "toc": True, "title_template": ""},
}

model.normalize(report)
print("validate:", validate.check(report))

target = OUT / "ПР6_Динамические_библиотеки_вариант_1"
target.with_suffix(".otchet").write_text(
    json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
ReportBuilder.build(report, str(target.with_suffix(".docx")))
print("saved:", target.with_suffix(".docx"))
