// Работа 1, вариант 1. Сумма чётных чисел.
// Контракт: n >= 0, затем ровно n целых чисел. При n = 0 сумма равна 0.
#include <cstddef>
#include <iostream>

int main() {
    std::size_t n = 0;
    if (!(std::cin >> n)) { std::cerr << "Input error\n"; return 1; }

    long long sum = 0;
    for (std::size_t i = 0; i < n; ++i) {
        int value = 0;
        if (!(std::cin >> value)) { std::cerr << "Input error\n"; return 1; }
        if (value % 2 == 0) sum += value;
    }
    std::cout << "Sum of even numbers: " << sum << '\n';
    return 0;
}
