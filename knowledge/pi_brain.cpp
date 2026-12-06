// pi_brain.cpp — C++17 twin of pi_brain.py
// String-path truncation toward zero, life-first reflex, GOSUB-style hierarchy.
// Compile: g++ -std=c++17 -O2 -o pi_brain pi_brain.cpp
#include <algorithm>
#include <cctype>
#include <iomanip>
#include <iostream>
#include <string>
#include <vector>

static const int PLACES = 6;

std::string trim(const std::string& s) {
    size_t b = 0;
    while (b < s.size() && std::isspace(static_cast<unsigned char>(s[b]))) ++b;
    size_t e = s.size();
    while (e > b && std::isspace(static_cast<unsigned char>(s[e - 1]))) --e;
    return s.substr(b, e - b);
}

std::string exact_cut(const std::string& value_str, int places = PLACES) {
    std::string s = trim(value_str);
    if (s.empty()) return "";
    std::string sign;
    if (s[0] == '+' || s[0] == '-') {
        sign = s.substr(0, 1);
        s = s.substr(1);
    }
    auto dot = s.find('.);
    if (dot == std::string::npos) {
        // integer: append decimal + named zeros (contract: 100 -> 100.000000)
        return sign + s + "." + std::string(places, '0);
    }
    std::string whole = s.substr(0, dot);
    std::string frac = s.substr(dot + 1);
    if (frac.size() > static_cast<size_t>(places)) frac = frac.substr(0, places);
    while (frac.size() < static_cast<size_t>(places)) frac.push_back('0);
    if (whole.empty()) whole = "0";
    return sign + whole + "." + frac;
}

struct CycleResult {
    std::string status;
    std::vector<std::string> log;
}

CycleResult brain_cycle(const std::string& sensor_value, bool threat = false) {
    CycleResult r;
    std::string raw = sensor_value;
    r.log.push_back("SENSE: " + raw);
    if (threat) {
        r.log.push_back("GATE: LIFE THREAT DETECTED");
        r.log.push_back("REFLEX: HOLD — verbal warning issued, no further steps");
        r.status = "HOLD";
        return r;
    }
    r.log.push_back("GATE: CLEAR");
    r.log.push_back("REFLEX: CLEAR");
    std::string cut = exact_cut(raw);
    r.log.push_back("PLAN: truncated=" + cut);
    r.log.push_back("MOTOR: PLACEHOLDER (no actuation)");
    r.log.push_back("RETURN: ALERT LOW");
    r.status = "ALERT LOW";
    return r;
}

int main() {
    struct Case { std::string raw; bool threat; std::string expected; };
    std::vector<Case> cases = {
        {"0.70710678", false, "0.707106"},
        {"12.3456789", false, "12.345678"},
        {"-.5", false, "-0.500000"},
        {"0.5", false, "0.500000"},
        {"100", false, "100.000000"},
        {"", false, ""},
        {"   ", false, ""},
        {".", false, "0.000000"},
        {"1.23456789", false, "1.234567"},
        {"-0.70710678", false, "-0.707106"},
    };
    int pass = 0;
    for (auto& c : cases) {
        auto r = brain_cycle(c.raw, c.threat);
        std::string got;
        for (auto& line : r.log) {
            if (line.rfind("PLAN: truncated=", 0) == 0)
                got = line.substr(std::string("PLAN: truncated=").size());
        }
        bool ok = (got == c.expected) && (r.status == (c.threat ? "HOLD" : "ALERT LOW"));
        if (ok) ++pass;
        std::cout << (ok ? "PASS" : "FAIL") << " " << c.raw << " -> " << got
                  << " expected " << c.expected << " " << r.status << "\n";
    }
    std::cout << pass << "/" << cases.size() << " passed\n";
    return pass == static_cast<int>(cases.size()) ? 0 : 1;
}
