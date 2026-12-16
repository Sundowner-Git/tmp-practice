#include <cstdint>
#include <cstdio>

extern "C" int64_t mul10(int64_t);
extern "C" uint64_t low32(uint64_t);
extern "C" int64_t sext32(int32_t);
extern "C" int64_t poly(int64_t);
extern "C" uint64_t test_checksum();

int main() {
    std::printf("mul10(7)=%lld low32=%llu sext32(-1)=%lld poly(2)=%lld\n",
                (long long)mul10(7), (unsigned long long)low32(0x123456789ABCDEF0ull),
                (long long)sext32(-1), (long long)poly(2));
    const uint64_t passed = test_checksum();
    std::printf("t2 checks: %llu из 16\n", (unsigned long long)passed);
    std::printf(passed == 16 ? "t2 - all OK\n" : "t2 - FAILED\n");
    return passed == 16 ? 0 : 1;
}
