// Работа 9, вариант 1. Минимум в дереве поиска.
// Контракт: корень дерева поиска. Бросает std::runtime_error на пустом дереве.
#include <iostream>
#include <stdexcept>

struct Node {
    int value;
    Node* left;
    Node* right;
};

Node* insert(Node* root, int value) {
    if (root == nullptr) return new Node{value, nullptr, nullptr};
    if (value < root->value) root->left = insert(root->left, value);
    else if (value > root->value) root->right = insert(root->right, value);
    return root;
}

int minValue(const Node* root) {
    if (root == nullptr) throw std::runtime_error("empty tree");
    while (root->left != nullptr) root = root->left;
    return root->value;
}

void freeTree(Node* root) {
    if (root == nullptr) return;
    freeTree(root->left);
    freeTree(root->right);
    delete root;
}

int main() {
    Node* root = nullptr;
    for (int value : {8, 3, 10, 1, 6, 14}) root = insert(root, value);
    std::cout << "min: " << minValue(root) << '\n';
    freeTree(root);
    try {
        std::cout << "min empty: " << minValue(nullptr) << '\n';
    } catch (const std::exception& error) {
        std::cout << "min empty: " << error.what() << '\n';
    }
    return 0;
}
