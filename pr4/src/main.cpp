#include "scanner.hpp"
#include <chrono>
#include <iostream>
#include <string>

namespace {
void usage() {
    std::cerr << "Usage: sigscan <path> [--sig STRING] [--depth N]"
                 " [--report FILE] [--ext EXT] [-h]\n";
}
}

int main(int argc, char* argv[]) {
    Options opt;
    for (int i = 1; i < argc; ++i) {
        const std::string arg = argv[i];
        if (arg == "-h" || arg == "--help") { usage(); return 0; }
        else if (arg == "--sig" && i + 1 < argc) opt.sig = argv[++i];
        else if (arg == "--depth" && i + 1 < argc) opt.depth = std::stoi(argv[++i]);
        else if (arg == "--report" && i + 1 < argc) opt.report = argv[++i];
        else if (arg == "--ext" && i + 1 < argc) opt.ext = argv[++i];
        else if (opt.path.empty()) opt.path = arg;
        else { std::cerr << "Unknown argument: " << arg << '\n'; return 2; }
    }
    if (opt.path.empty()) { usage(); return 2; }

    const auto start = std::chrono::steady_clock::now();
    try {
        Scanner scanner(opt);
        scanner.run();
        const auto ms = std::chrono::duration_cast<std::chrono::milliseconds>(
            std::chrono::steady_clock::now() - start).count();
        scanner.printSummary(ms);
        return scanner.threats() > 0 ? 1 : 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 2;
    }
}
