// Работа 4, вариант 1. Удаление повторов с сохранением порядка.
// Контракт: порядок первых вхождений сохраняется, исходный вектор
// не меняется; пустой вектор даёт пустой результат.
#include <iostream>
#include <unordered_set>
#include <vector>

std::vector<int> removeDuplicates(const std::vector<int>& src) {
    std::vector<int> out;
    out.reserve(src.size());
    std::unordered_set<int> seen;
    for (int value : src) {
        if (seen.insert(value).second) out.push_back(value);
    }
    return out;
}

int main() {
    std::vector<int> data;
    for (int value; std::cin >> value;) data.push_back(value);
    const std::vector<int> unique = removeDuplicates(data);
    std::cout << "before: " << data.size() << ", after: " << unique.size() << '\n';
    for (int value : unique) std::cout << value << ' ';
    std::cout << '\n';
    return 0;
}
