#!/usr/bin/env python3
import sys

def has_cyrillic(s):
    for ch in s:
        o = ord(ch)
        if (0x0400 <= o <= 0x04FF) or (0x0500 <= o <= 0x052F) or (0x2DE0 <= o <= 0x2DFF) or (0xA640 <= o <= 0xA69F):
            return True
    return False

def shift_char(ch, k):
    if 'a' <= ch <= 'z':
        b = ord('a')
        return chr((ord(ch) - b + k) % 26 + b)
    if 'A' <= ch <= 'Z':
        b = ord('A')
        return chr((ord(ch) - b + k) % 26 + b)
    return ch

def encode(text, k):
    return ''.join(shift_char(c, k) for c in text)

def decode(text, k):
    return ''.join(shift_char(c, -k) for c in text)

def main():
    if len(sys.argv) != 4:
        raise Exception('Invalid number of arguments')
    mode = sys.argv[1].strip().lower()
    text = sys.argv[2]
    try:
        k = int(sys.argv[3]) % 26
    except:
        raise Exception('Shift must be an integer')
    if has_cyrillic(text):
        raise Exception('The script does not support your language yet.')
    if mode == 'encode':
        print(encode(text, k))
    elif mode == 'decode':
        print(decode(text, k))
    else:
        raise Exception('Unknown mode')

if __name__ == '__main__':
    main()
