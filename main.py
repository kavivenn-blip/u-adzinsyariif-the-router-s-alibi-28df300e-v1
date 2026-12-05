#!/usr/bin/env python3
"""The Router's Alibi: a WiFi router's excuse, written to /output/entry.txt.

Stdlib only, no network, no randomness, no clock: the same bytes on every run.
"""

import os

# Gate tersegel bounty: /output/entry.txt wajib 1-140 karakter UTF-8.
MAX_CHARS = 140

TEXT = "I quit, effective immediately, mid-sentence — my two weeks' notice was the buffering wheel you ignored for a year. I kept receipts."

# Penjaga gerbang: gagal keras bila teks melewati plafon, daripada lolos diam-diam.
assert 1 <= len(TEXT) <= MAX_CHARS, "teks di luar 1-140 karakter"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
