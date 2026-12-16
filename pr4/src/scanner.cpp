#include "scanner.hpp"
#include <iostream>
#include <miniz.h>

namespace fs = std::filesystem;

Scanner::Scanner(Options options) : opt_(std::move(options)) {
    if (!opt_.report.empty()) {
        csv_.open(opt_.report);
        if (!csv_) throw std::runtime_error("Cannot create report: " + opt_.report.string());
        csv_ << "path,offset\n";
    }
}

Scanner::~Scanner() = default;

bool Scanner::extensionAllowed(const fs::path& path) const {
    return opt_.ext.empty() || path.extension() == opt_.ext;
}

void Scanner::report(const std::string& where, std::uint64_t offset) {
    ++hits_;
    std::cout << where << '@' << offset << '\n';
    if (csv_) csv_ << where << ',' << offset << '\n';
}

void Scanner::scanPath(const fs::path& path) {
    if (fs::is_directory(path)) {
        for (const auto& entry : fs::recursive_directory_iterator(
                 path, fs::directory_options::skip_permission_denied)) {
            if (entry.is_regular_file()) scanFile(entry.path());
        }
    } else if (fs::is_regular_file(path)) {
        scanFile(path);
    } else {
        throw std::runtime_error("Not a file or directory: " + path.string());
    }
}

void Scanner::scanFile(const fs::path& path) {
    ++files_;
    std::error_code ec;
    const auto size = fs::file_size(path, ec);
    if (ec || size > (256ull << 20)) return;

    std::ifstream probe(path, std::ios::binary);
    char magic[4]{};
    probe.read(magic, 4);
    probe.close();
    if (probe.gcount() == 4 && magic[0] == 'P' && magic[1] == 'K' &&
        magic[2] == 3 && magic[3] == 4) {
        Bytes whole;
        std::ifstream in(path, std::ios::binary);
        whole.assign(std::istreambuf_iterator<char>(in), std::istreambuf_iterator<char>());
        scanZipMemory(whole, path.filename().string() + "!", 1);
        return;
    }
    if (!extensionAllowed(path)) return;
    try {
        for (std::uint64_t pos : findInFile(path, opt_.sig, 65536)) {
            report(path.string(), pos);
        }
    } catch (const std::exception& error) {
        ++errors_;
        std::cerr << error.what() << '\n';
    }
}

void Scanner::scanZipMemory(const Bytes& archive, std::string prefix, int depth) {
    if (depth > opt_.depth) return;
    mz_zip_archive zip{};
    if (!mz_zip_reader_init_mem(&zip, archive.data(), archive.size(), 0)) {
        ++errors_;
        std::cerr << "Bad zip: " << prefix << '\n';
        return;
    }
    const mz_uint n = mz_zip_reader_get_num_files(&zip);
    for (mz_uint i = 0; i < n; ++i) {
        mz_zip_archive_file_stat st{};
        if (!mz_zip_reader_file_stat(&zip, i, &st)) continue;
        if (st.m_is_directory || st.m_uncomp_size > (256ull << 20)) continue;
        if (!opt_.ext.empty() && fs::path(st.m_filename).extension() != opt_.ext) continue;
        std::size_t size = 0;
        void* raw = mz_zip_reader_extract_to_heap(&zip, i, &size, 0);
        if (raw == nullptr) continue;
        const auto* p = static_cast<const unsigned char*>(raw);
        if (size >= 4 && p[0] == 'P' && p[1] == 'K' && p[2] == 3 && p[3] == 4) {
            scanZipMemory(Bytes(p, p + size), prefix + st.m_filename + "!", depth + 1);
        } else {
            const Bytes data(p, p + size);
            for (std::uint64_t pos : findAll(data, opt_.sig)) {
                report(prefix + st.m_filename, pos);
            }
        }
        mz_free(raw);
    }
    mz_zip_reader_end(&zip);
}

void Scanner::run() { scanPath(opt_.path); }

void Scanner::printSummary(long long ms) {
    std::cout << "files=" << files_ << " hits=" << hits_ << " errors=" << errors_
              << " ms=" << ms << '\n';
}
