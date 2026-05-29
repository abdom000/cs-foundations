#!/usr/bin/env python3
import sys, os

class Research:
    def __init__(self, path):
        self.path = path

    def file_reader(self):
        if not os.path.isfile(self.path):
            raise Exception('File not found')
        with open(self.path, 'r', encoding='utf-8') as f:
            text = f.read()
        lines = text.splitlines()
        if len(lines) < 2:
            raise Exception('Bad file')
        head = lines[0]
        h = head.split(',')
        if len(h) != 2 or h[0] == '' or h[1] == '':
            raise Exception('Bad header')
        for line in lines[1:]:
            parts = line.split(',')
            if len(parts) != 2:
                raise Exception('Bad line')
            a, b = parts[0].strip(), parts[1].strip()
            if a not in ('0','1') or b not in ('0','1') or a == b:
                raise Exception('Bad line')
        return text

def main():
    if len(sys.argv) != 2:
        return
    try:
        r = Research(sys.argv[1])
        print(r.file_reader(), end='')
    except Exception:
        pass

if __name__ == '__main__':
    main()
