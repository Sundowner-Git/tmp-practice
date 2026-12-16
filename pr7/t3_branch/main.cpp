#include <cstdint>
#include <cstdio>

extern "C" int64_t max3(int64_t, int64_t, int64_t);
extern "C" uint64_t gcd(uint64_t, uint64_t);
extern "C" int checked_add(int64_t, int64_t, int64_t*);
extern "C" uint64_t t3_var(uint64_t);
extern "C" uint64_t test_checksum();

int main() {
    int64_t out = 0;
    const int ok = checked_add(2, 3, &out);
    std::printf("max3=%lld gcd=%llu checked_add=%d/%lld t3_var(5)=%llu\n",
                (long long)max3(4, 9, 2), (unsigned long long)gcd(48, 36), ok,
                (long long)out, (unsigned long long)t3_var(5));
    const uint64_t passed = test_checksum();
    std::printf("t3 checks: %llu из 35\n", (unsigned long long)passed);
    std::printf(passed == 35 ? "t3 - all OK\n" : "t3 - FAILED\n");
    return passed == 35 ? 0 : 1;
}
