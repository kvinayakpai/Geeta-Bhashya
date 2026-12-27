#!/usr/bin/env python3
"""Devanagari -> Kannada script conversion (script change only, no change of words).

The two Unicode blocks are laid out in parallel, so most letters move by a
fixed offset (0x0900 -> 0x0C80). Sanskrit e/o are long vowels, which the
offset already maps to Kannada long e/o (ಏ ೇ ಓ ೋ). Dandas stay as they are,
digits become Kannada digits. Anything outside the Devanagari block
(Latin, punctuation, spaces) is left untouched.
"""
import sys

SPECIAL = {
    '\u0950': 'ಓಂ',       # OM
    '\u0964': '।',         # danda kept
    '\u0965': '॥',         # double danda kept
    '\u0970': '.',         # abbreviation sign
    '\u093d': '\u0cbd',    # avagraha
    '\u0901': '\u0c81',    # candrabindu
    '\u0933': '\u0cb3',    # La
    '\u0934': '\u0cb3',    # nukta La -> La
    '\u0931': '\u0cb1',    # nukta ra
    '\u0929': '\u0ca8',    # nukta na -> na
    '\u093c': '',          # nukta dropped
}
for d in range(10):
    SPECIAL[chr(0x0966 + d)] = chr(0x0CE6 + d)

def conv_char(c):
    o = ord(c)
    if c in SPECIAL:
        return SPECIAL[c]
    if 0x0900 <= o <= 0x097F:
        k = o + 0x380
        try:
            import unicodedata
            unicodedata.name(chr(k))
            return chr(k)
        except ValueError:
            return c
    return c

def dev2kn(s):
    return ''.join(conv_char(c) for c in s)

if __name__ == '__main__':
    data = sys.stdin.read() if len(sys.argv) < 2 else open(sys.argv[1], encoding='utf-8').read()
    sys.stdout.write(dev2kn(data))
