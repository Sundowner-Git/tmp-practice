// Работа 7, вариант 1. Количество узлов односвязного списка.
// Контракт: голова списка или nullptr. Список освобождается после подсчёта.
#include <cstddef>
#include <iostream>

struct Node {
    int value;
    Node* next;
};

void pushFront(Node*& head, int value) { head = new Node{value, head}; }

std::size_t countNodes(const Node* head) {
    std::size_t count = 0;
    for (const Node* node = head; node != nullptr; node = node->next) ++count;
    return count;
}

void freeList(Node*& head) {
    while (head != nullptr) {
        Node* next = head->next;
        delete head;
        head = next;
    }
}

int main() {
    Node* head = nullptr;
    for (int value : {5, 7, 2, 7, 4}) pushFront(head, value);
    std::cout << "nodes: " << countNodes(head) << '\n';
    freeList(head);
    std::cout << "after free: " << countNodes(head) << '\n';
    return 0;
}
