#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
#include <cctype>

// SCOMA + Circular Voice Seat Dispatcher
// C++ version. English spine. 12 o'clock if-then-else.
// String-first. Fail-closed. No float for decisions.

std::string to_lower(const std::string& s) {
    std::string out = s;
    std::transform(out.begin(), out.end(), out.begin(),
                   [](unsigned char c){ return std::tolower(c); });
    return out;
}

std::string trim(const std::string& s) {
    size_t start = s.find_first_not_of(" \t\n\r");
    if (start == std::string::npos) return "";
    size_t end = s.find_last_not_of(" \t\n\r");
    return s.substr(start, end - start + 1);
}

std::string dispatcher(const std::string& transcript) {
    if (transcript.empty()) return "process";
    std::string t = to_lower(trim(transcript));
    if (t.find("hey shepherd") != std::string::npos || t.find("hey, shepherd") != std::string::npos)
        return "wake";
    if (t.find("pause") != std::string::npos || t.find("hold") != std::string::npos || t.find("wait") != std::string::npos)
        return "pause";
    if (t.find("good night") != std::string::npos || t.find("that's all for the day") != std::string::npos ||
        t.find("that's all") != std::string::npos || t.find("done") != std::string::npos || t.find("stop") != std::string::npos)
        return "close";
    return "process";
}

bool scoma_keepalive_check(const std::string& freq_hz, const std::string& expected = "196") {
    if (freq_hz.empty()) return false;
    return trim(freq_hz) == expected;
}

struct Result {
    std::string input;
    std::string action;
    std::string response;
};

std::vector<Result> run_loop(const std::vector<std::string>& inputs) {
    std::vector<Result> results;
    bool active = false;
    for (const auto& text : inputs) {
        std::string action = dispatcher(text);
        Result r{text, action, ""};
        if (action == "close") {
            r.response = "Good night.";
            results.push_back(r);
            break;
        }
        if (action == "pause") {
            r.response = "Paused.";
            results.push_back(r);
            active = false;
            continue;
        }
        if (action == "wake") {
            r.response = "I'm listening.";
            results.push_back(r);
            active = true;
            continue;
        }
        if (active && action == "process") {
            r.response = "You said: " + text;
            results.push_back(r);
        } else {
            r.response = "ignored";
            results.push_back(r);
        }
    }
    return results;
}

int main() {
    std::vector<std::pair<std::string, std::string>> test_cases = {
        {"hey shepherd", "wake"},
        {"pause", "pause"},
        {"good night", "close"},
        {"hello world", "process"},
        {"", "process"},
        {"HEY SHEPHERD", "wake"},
        {"stop", "close"},
        {"wait", "pause"},
    };
    std::cout << "=== Dispatcher Error Test ===\n";
    bool all_pass = true;
    for (const auto& tc : test_cases) {
        std::string got = dispatcher(tc.first);
        bool pass = (got == tc.second);
        if (!pass) all_pass = false;
        std::cout << (pass ? "PASS" : "FAIL") << ": '" << tc.first << "' -> " << got
                  << " (expected " << tc.second << ")\n";
    }
    std::cout << "Dispatcher all_pass: " << (all_pass ? "True" : "False") << "\n";

    std::cout << "\n=== SCOMA Keep-Alive Test ===\n";
    std::vector<std::pair<std::string, bool>> ka_tests = {
        {"196", true}, {"197", false}, {"196 ", true}, {"", false}, {"196.0", false}
    };
    bool ka_pass = true;
    for (const auto& kt : ka_tests) {
        bool got = scoma_keepalive_check(kt.first);
        bool pass = (got == kt.second);
        if (!pass) ka_pass = false;
        std::cout << (pass ? "PASS" : "FAIL") << ": '" << kt.first << "' -> " << got
                  << " (expected " << kt.second << ")\n";
    }
    std::cout << "Keep-alive all_pass: " << (ka_pass ? "True" : "False") << "\n";

    std::cout << "\n=== Circular Loop Simulation ===\n";
    std::vector<std::string> sim_inputs = {"hey shepherd", "what time is it", "pause", "hello", "good night"};
    auto results = run_loop(sim_inputs);
    for (const auto& r : results) {
        std::cout << "('" << r.input << "', '" << r.action << "', '" << r.response << "')\n";
    }
    return (all_pass && ka_pass) ? 0 : 1;
}
