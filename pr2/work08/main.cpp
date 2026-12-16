// Работа 8, вариант 1. Количество листьев дерева.
// Контракт: корень дерева или nullptr. Лист — узел без потомков.
#include <cstddef>
#include <iostream>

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

std::size_t countLeaves(const Node* root) {
    if (root == nullptr) return 0;
    if (root->left == nullptr && root->right == nullptr) return 1;
    return countLeaves(root->left) + countLeaves(root->right);
}

void freeTree(Node* root) {
    if (root == nullptr) return;
    freeTree(root->left);
    freeTree(root->right);
    delete root;
}

int main() {
    Node* root = nullptr;
    for (int value : {8, 3, 10, 1, 6, 14, 4, 7, 13}) root = insert(root, value);
    std::cout << "leaves: " << countLeaves(root) << '\n';
    freeTree(root);
    return 0;
}
