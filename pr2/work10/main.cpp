// Работа 10, вариант 1. Дерево из файла, разделитель «;».
// Контракт: файл с целыми числами через «;», без пробелов и перевода строки
// в конце. Бросает std::runtime_error на нецифровом символе и пустом элементе.
#include <cstddef>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

struct Node {
    int value;
    Node* left;
    Node* right;
};

std::vector<int> parseLine(const std::string& line) {
    std::vector<int> values;
    std::size_t start = 0;
    while (true) {
        const std::size_t pos = line.find(';', start);
        const std::string item = line.substr(start, pos - start);
        if (item.empty()) throw std::runtime_error("empty element at " + std::to_string(start));
        std::size_t used = 0;
        const int value = std::stoi(item, &used);
        if (used != item.size()) {
            throw std::runtime_error("bad character at position " + std::to_string(start + used));
        }
        values.push_back(value);
        if (pos == std::string::npos) break;
        start = pos + 1;
    }
    return values;
}

Node* insert(Node* root, int value) {
    if (root == nullptr) return new Node{value, nullptr, nullptr};
    if (value < root->value) root->left = insert(root->left, value);
    else if (value > root->value) root->right = insert(root->right, value);
    return root;
}

std::size_t countNodes(const Node* root) {
    if (root == nullptr) return 0;
    return 1 + countNodes(root->left) + countNodes(root->right);
}

void freeTree(Node* root) {
    if (root == nullptr) return;
    freeTree(root->left);
    freeTree(root->right);
    delete root;
}

int main(int argc, char* argv[]) {
    if (argc < 2) { std::cerr << "Usage: work10 <file>\n"; return 2; }
    try {
        std::ifstream in(argv[1]);
        if (!in) throw std::runtime_error(std::string("Cannot open: ") + argv[1]);
        std::string line;
        std::getline(in, line);

        Node* root = nullptr;
        for (int value : parseLine(line)) root = insert(root, value);

        std::cout << "root: " << root->value << ", left: "
                  << countNodes(root->left) << ", right: " << countNodes(root->right) << '\n';
        freeTree(root);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
    return 0;
}
