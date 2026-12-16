// Работа 5, вариант 1. Разбор номера порта.
// Контракт: строка из 1–5 цифр. Возвращает порт.
// Бросает std::invalid_argument при пустой строке или нецифровом символе,
// std::out_of_range при значении вне 1..65535.
#include <iostream>
#include <stdexcept>
#include <string>

int parsePort(const std::string& text) {
    if (text.empty()) throw std::invalid_argument("empty port");

    std::size_t used = 0;
    int value = 0;
    try {
        value = std::stoi(text, &used);
    } catch (const std::out_of_range&) {
        throw std::out_of_range("port out of range: " + text);
    }
    if (used != text.size()) throw std::invalid_argument("bad character: " + text);
    if (value < 1 || value > 65535) throw std::out_of_range("port out of range: " + text);
    return value;
}

int main() {
    const std::string samples[]{"0", "1", "8080", "65535", "65536", "80a", "", "-1"};
    for (const std::string& text : samples) {
        try {
            std::cout << '"' << text << "\": " << parsePort(text) << '\n';
        } catch (const std::exception& error) {
            std::cout << '"' << text << "\": " << error.what() << '\n';
        }
    }
    return 0;
}
