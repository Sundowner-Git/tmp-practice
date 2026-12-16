// Работа 6, вариант 1. Количество строк в файле.
// Контракт: путь к существующему файлу. Бросает std::runtime_error,
// если файл не открывается; последняя строка без перевода учитывается.
#include <cstddef>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>

std::size_t countLines(const std::filesystem::path& file) {
    std::ifstream in(file);
    if (!in) throw std::runtime_error("Cannot open input file: " + file.string());

    std::size_t count = 0;
    std::string line;
    while (std::getline(in, line)) ++count;
    return count;
}

int main(int argc, char* argv[]) {
    if (argc < 2) { std::cerr << "Usage: work06 <file>\n"; return 2; }
    try {
        std::cout << "lines: " << countLines(argv[1]) << '\n';
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
    return 0;
}
