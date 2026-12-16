#include <cstdint>
#include <cstdio>

extern "C" int64_t apply_sum(const int32_t*, size_t, int64_t (*)(int32_t));
extern "C" int check_integrity(const uint8_t*, size_t, uint32_t);
extern "C" uint32_t hash_v(const uint8_t*, size_t);
extern "C" uint64_t test_checksum();
extern "C" int64_t fact_rec(int64_t);

extern "C" uint32_t fnv1a_ref(const uint8_t* p, size_t n) {
    uint32_t h = 2166136261u;
    for (size_t i = 0; i < n; ++i) {
        h ^= p[i];
        h *= 16777619u;
    }
    return h;
}

extern "C" uint32_t djb2_ref(const uint8_t* p, size_t n) {
    uint32_t h = 5381u;
    for (size_t i = 0; i < n; ++i) h = h * 33u + p[i];
    return h;
}

int main() {
    const int32_t data[3] = {1, 2, 3};
    const auto* text = reinterpret_cast<const uint8_t*>("hello");
    std::printf("hash_v(hello)=%u ref=%u integrity=%d\n", hash_v(text, 5),
                djb2_ref(text, 5), check_integrity(text, 5, fnv1a_ref(text, 5)));
    std::printf("apply_sum=%lld\n",
                (long long)apply_sum(data, 3, [](int32_t x) -> int64_t { return x * 3; }));
    std::printf("fact_rec(5)=%lld\n", (long long)fact_rec(5));
    const uint64_t passed = test_checksum();
    std::printf("t5 checks: %llu из 18\n", (unsigned long long)passed);
    std::printf(passed == 18 ? "t5 - all OK\n" : "t5 - FAILED\n");
    return passed == 18 ? 0 : 1;
}
