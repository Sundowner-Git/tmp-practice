// Работа 2, вариант 1. Проверка високосности года.
// Контракт: 1 <= year <= 9999. Возвращает true, если год високосный
// по григорианскому календарю; для значений вне контракта поведение
// не определено.
#include <array>
#include <iostream>

bool isLeap(int year) {
    return (year % 4 == 0 && year % 100 != 0) || year % 400 == 0;
}

int main() {
    const std::array<int, 6> years{2024, 1900, 2000, 2023, 2100, 2400};
    for (int year : years) {
        std::cout << year << ": " << (isLeap(year) ? "true" : "false") << '\n';
    }
    return 0;
}
