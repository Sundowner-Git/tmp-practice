# pr6 — динамические библиотеки

Пять задач: экспорт функций, передача массива, явная загрузка через LoadLibraryA.

Код и сборка: https://github.com/Sundowner-Git/dll-task

    cmake -S . -B build-mingw -DCMAKE_TOOLCHAIN_FILE=$PWD/toolchain-mingw.cmake
    cmake --build build-mingw -j
    wine build-mingw/task1/Task1.exe

Выводы прогонов — `results/`.
