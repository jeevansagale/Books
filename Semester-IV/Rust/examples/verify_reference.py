#!/usr/bin/env python3
"""Independent reference check for the Rust guide's sample data.

This Python script verifies expected word-count output and numeric invariants.
It does NOT compile or execute Rust. All Rust source files are marked NOT EXECUTED.
"""
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sample = (ROOT / "word_count" / "sample.txt").read_text(encoding="utf-8")

def word_counts(text: str) -> Counter[str]:
    result: Counter[str] = Counter()
    for raw_word in text.split():
        start = 0
        end = len(raw_word)
        while start < end and not raw_word[start].isalnum():
            start += 1
        while end > start and not raw_word[end - 1].isalnum():
            end -= 1
        word = raw_word[start:end].lower()
        if word:
            result[word] += 1
    return result

counts = word_counts(sample)
assert sum(counts.values()) == 17
assert counts["rust"] == 2
assert counts["ownership"] == 2
assert counts["makes"] == 2
assert counts["borrowing"] == 1

expected_top_10 = [
    ("makes", 2),
    ("ownership", 2),
    ("rust", 2),
    ("and", 1),
    ("borrowing", 1),
    ("explicit", 1),
    ("lifetimes", 1),
    ("management", 1),
    ("memory", 1),
    ("programming", 1),
]
actual_top_10 = sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:10]
assert actual_top_10 == expected_top_10

print(f"Sample words counted: {sum(counts.values())}")
print(f"Distinct words: {len(counts)}")
print("Expected top 10:")
for word, count in expected_top_10:
    print(f"{count:>4}  {word}")
print("All Python reference assertions: PASS")
print("Rust compiler execution: NOT PERFORMED (rustc/cargo unavailable in build environment)")
