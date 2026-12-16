#pragma once
#include "search.hpp"
#include <cstddef>
#include <filesystem>
#include <fstream>
#include <string>

struct Options {
    std::filesystem::path path;
    std::string sig = "TMP{VIRUS}";
    int depth = 3;
    std::filesystem::path report;
    std::string ext;
};

class Scanner {
public:
    explicit Scanner(Options options);
    ~Scanner();
    void run();
    void printSummary(long long ms);
    std::size_t threats() const { return hits_; }

private:
    void scanPath(const std::filesystem::path& path);
    void scanFile(const std::filesystem::path& path);
    void scanZipMemory(const Bytes& archive, const std::string prefix, int depth);
    void listZip(const std::filesystem::path& path);
    bool extensionAllowed(const std::filesystem::path& path) const;
    void report(const std::string& where, std::uint64_t offset);

    Options opt_;
    std::size_t files_ = 0;
    std::size_t hits_ = 0;
    std::size_t errors_ = 0;
    std::ofstream csv_;
};
