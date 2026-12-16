# pr8 — сканер сигнатур на ассемблере

Сигнатура варианта 1: `CA BA BE 00 FE 01`. Обход каталога рекурсивный, есть count_sig.

    ./make_testdata.sh
    cmake -S . -B build && cmake --build build -j
    ./build/sigscanasm testdata
