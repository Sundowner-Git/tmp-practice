// Работа 11, вариант 1. Надёжность и эффективность.
// checkedAdd, итеративная вставка, сумма с явным стеком, проверка инварианта,
// потоковое построение дерева без рекурсии.
#include <cstddef>
#include <iostream>
#include <limits>
#include <optional>
#include <stack>
#include <vector>

struct Node {
    int value;
    Node* left;
    Node* right;
};

// Контракт: a, b — любые int. Возвращает сумму или std::nullopt при переполнении.
std::optional<int> checkedAdd(int a, int b) {
    const long long sum = static_cast<long long>(a) + b;
    if (sum < std::numeric_limits<int>::min() || sum > std::numeric_limits<int>::max()) {
        return std::nullopt;
    }
    return static_cast<int>(sum);
}

// Итеративная вставка: без рекурсии, стек фиксирован глубиной дерева.
void insertIterative(Node*& root, int value) {
    Node** link = &root;
    while (*link != nullptr) {
        link = value < (*link)->value ? &(*link)->left : &(*link)->right;
    }
    *link = new Node{value, nullptr, nullptr};
}

// Сумма без рекурсии: явный стек узлов.
long long sumExplicitStack(const Node* root) {
    long long total = 0;
    std::vector<const Node*> stack;
    if (root != nullptr) stack.push_back(root);
    while (!stack.empty()) {
        const Node* node = stack.back();
        stack.pop_back();
        total += node->value;
        if (node->left != nullptr) stack.push_back(node->left);
        if (node->right != nullptr) stack.push_back(node->right);
    }
    return total;
}

// Инвариант дерева поиска: границы (lo, hi).
bool isBst(const Node* root, long long lo, long long hi) {
    if (root == nullptr) return true;
    if (root->value <= lo || root->value >= hi) return false;
    return isBst(root->left, lo, root->value) && isBst(root->right, root->value, hi);
}

void freeTree(Node* root) {
    if (root == nullptr) return;
    freeTree(root->left);
    freeTree(root->right);
    delete root;
}

int main() {
    Node* root = nullptr;
    for (int value : {8, 3, 10, 1, 6, 14, 4, 7, 13}) insertIterative(root, value);

    std::cout << "sum: " << sumExplicitStack(root) << '\n';
    std::cout << "bst: " << (isBst(root, std::numeric_limits<long long>::min(),
                                  std::numeric_limits<long long>::max()) ? "true" : "false")
              << '\n';

    const auto ok = checkedAdd(2, 2);
    const auto overflow = checkedAdd(std::numeric_limits<int>::max(), 1);
    std::cout << "checkedAdd(2, 2): " << (ok ? std::to_string(*ok) : "overflow") << '\n';
    std::cout << "checkedAdd(max, 1): " << (overflow ? std::to_string(*overflow) : "overflow")
              << '\n';

    freeTree(root);
    return 0;
}
