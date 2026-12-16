// Работа 3, вариант 1. Количество слов в строке.
// Контракт: строка передаётся по константной ссылке и не меняется.
// Разделителем считается любой пробельный символ; пустая строка даёт 0.
#include <cstddef>
#include <iostream>
#include <sstream>
#include <string>

std::size_t countWords(const std::string& line) {
    std::istringstream in(line);
    std::string token;
    std::size_t count = 0;
    while (in >> token) ++count;
    return count;
}

int main() {
    std::string line;
    while (std::getline(std::cin, line)) {
        std::cout << "words: " << countWords(line) << '\n';
    }
    return 0;
}
