#!/usr/bin/env python3
"""
SCOMA + Circular Voice Seat Dispatcher
Python version. English spine. 12 o'clock if-then-else.
Wake / Pause / Close / Process.
Simulated SCOMA 196 Hz keep-alive check.
Fail-closed. String-first. No float64 for decisions.
"""
import sys
from typing import Tuple

WAKE = ("hey shepherd", "hey, shepherd")
PAUSE = ("pause", "hold", "wait")
CLOSE = ("good night", "that's all for the day", "that's all", "done", "stop")

def dispatcher(transcript: str) -> str:
    """12 o'clock if-then-else. Returns action string. Fail-closed to process if unknown."""
    if not transcript or not isinstance(transcript, str):
        return "process"
    t = transcript.strip().lower()
    if any(w in t for w in WAKE):
        return "wake"
    if any(w in t for w in PAUSE):
        return "pause"
    if any(w in t for w in CLOSE):
        return "close"
    return "process"

def scoma_keepalive_check(freq_hz: str, expected: str = "196") -> bool:
    """String comparison for 196 Hz keep-alive. No float. Exact match."""
    if not freq_hz or not isinstance(freq_hz, str):
        return False
    return freq_hz.strip() == expected

def run_loop(inputs: list) -> list:
    """Simulate circular loop. Returns list of (input, action, response)."""
    results = []
    active = False
    for text in inputs:
        action = dispatcher(text)
        if action == "close":
            results.append((text, action, "Good night."))
            break
        if action == "pause":
            results.append((text, action, "Paused."))
            active = False
            continue
        if action == "wake":
            results.append((text, action, "I'm listening."))
            active = True
            continue
        if active and action == "process":
            results.append((text, action, f"You said: {text}"))
        else:
            results.append((text, action, "ignored"))
    return results

def main():
    # Test cases for error testing
    test_cases = [
        ("hey shepherd", "wake"),
        ("pause", "pause"),
        ("good night", "close"),
        ("hello world", "process"),
        ("", "process"),
        ("HEY SHEPHERD", "wake"),
        ("stop", "close"),
        ("wait", "pause"),
    ]
    print("=== Dispatcher Error Test ===")
    all_pass = True
    for text, expected in test_cases:
        got = dispatcher(text)
        status = "PASS" if got == expected else "FAIL"
        if status == "FAIL":
            all_pass = False
        print(f"{status}: '{text}' -> {got} (expected {expected})")
    print(f"Dispatcher all_pass: {all_pass}")

    print("\n=== SCOMA Keep-Alive Test ===")
    ka_tests = [("196", True), ("197", False), ("196 ", True), ("", False), ("196.0", False)]
    ka_pass = True
    for freq, exp in ka_tests:
        got = scoma_keepalive_check(freq)
        status = "PASS" if got == exp else "FAIL"
        if status == "FAIL":
            ka_pass = False
        print(f"{status}: '{freq}' -> {got} (expected {exp})")
    print(f"Keep-alive all_pass: {ka_pass}")

    print("\n=== Circular Loop Simulation ===")
    sim_inputs = ["hey shepherd", "what time is it", "pause", "hello", "good night"]
    results = run_loop(sim_inputs)
    for r in results:
        print(r)
    return 0 if all_pass and ka_pass else 1

if __name__ == "__main__":
    sys.exit(main())
