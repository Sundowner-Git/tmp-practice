#include <cstdint>
#include <cstdio>

extern "C" size_t my_strlen(const char*);
extern "C" void xor_buf(uint8_t*, size_t, uint8_t);
extern "C" void to_hex(const uint8_t*, size_t, char*);
extern "C" size_t count_byte(const uint8_t*, size_t, uint8_t);
extern "C" uint64_t test_checksum();

int main() {
    uint8_t buf[3] = {1, 2, 3};
    xor_buf(buf, 3, 0xFF);
    char hex[8] = {};
    const uint8_t raw[2] = {0xAB, 0x0F};
    to_hex(raw, 2, hex);
    std::printf("strlen=%zu hex=%s count=%zu\n", my_strlen("hello"), hex,
                count_byte(reinterpret_cast<const uint8_t*>("aaab"), 4, 'a'));
    const uint64_t passed = test_checksum();
    std::printf("t4 checks: %llu из 17\n", (unsigned long long)passed);
    std::printf(passed == 17 ? "t4 - all OK\n" : "t4 - FAILED\n");
    return passed == 17 ? 0 : 1;
}
