#include <cstdint>
#include <cstdio>

// Задание 1: функции для дизассемблирования.
int add(int a, int b) { return a + b; }

int64_t mul_add(int64_t a, int64_t b, int64_t c) { return a * b + c; }

int max_of(int a, int b) { return a > b ? a : b; }

int sum_to(int n) {
    int s = 0;
    for (int i = 1; i <= n; ++i) s += i;
    return s;
}

// Вариант 1: значение y = 258.
int var_fn(int x) { return x * 3; }

int main() {
    int x = 258;
    int m = -1;
    unsigned u = 0x7FFFFFFFu;
    int v = 1000;
    int r1 = add(2, 3);
    int64_t r2 = mul_add(6, 7, 100);
    int r3 = max_of(-5, 4);
    int r4 = sum_to(10);
    std::printf("x=%d m=%d u=%u v=%d\n", x, m, u, v);
    std::printf("add=%d mul_add=%lld max_of=%d sum_to=%d\n",
                r1, static_cast<long long>(r2), r3, r4);
    std::printf("var_fn(x)=%d\n", var_fn(x));
    return 0;
}
