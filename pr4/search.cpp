#include "search.hpp"
#include <algorithm>
#include <fstream>
#include <functional>
#include <stdexcept>

std::vector<std::uint64_t> findAll(const Bytes& data, const std::string& sig) {
    std::vector<std::uint64_t> result;
    if (sig.empty() || data.size() < sig.size()) return result;
    const Bytes pattern(sig.begin(), sig.end());
    std::boyer_moore_horspool_searcher searcher(pattern.begin(), pattern.end());
    auto it = data.begin();
    while (true) {
        it = std::search(it, data.end(), searcher);
        if (it == data.end()) break;
        result.push_back(static_cast<std::uint64_t>(it - data.begin()));
        ++it;
    }
    return result;
}

std::vector<std::uint64_t> findInFile(const std::filesystem::path& file,
                                      const std::string& sig,
                                      std::size_t blockSize) {
    std::ifstream in(file, std::ios::binary);
    if (!in) throw std::runtime_error("Cannot open: " + file.string());
    if (sig.empty()) throw std::runtime_error("Empty signature");
    if (blockSize < sig.size()) blockSize = sig.size();

    std::vector<std::uint64_t> result;
    Bytes buf;
    std::uint64_t bufStart = 0;
    const std::size_t keep = sig.size() - 1;

    while (true) {
        const std::size_t old = buf.size();
        buf.resize(old + blockSize);
        in.read(reinterpret_cast<char*>(buf.data() + old),
                static_cast<std::streamsize>(blockSize));
        const std::size_t got = static_cast<std::size_t>(in.gcount());
        buf.resize(old + got);
        if (got == 0) break;
        for (std::uint64_t pos : findAll(buf, sig)) result.push_back(bufStart + pos);
        const std::size_t drop = buf.size() > keep ? buf.size() - keep : 0;
        buf.erase(buf.begin(), buf.begin() + static_cast<std::ptrdiff_t>(drop));
        bufStart += drop;
    }
    return result;
}
