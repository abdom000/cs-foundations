#!/usr/bin/env python3
import sys, os

class Research:
    def __init__(self, path):
        self.path = path

    def file_reader(self, has_header=True):
        if not os.path.isfile(self.path):
            raise Exception('File not found')
        with open(self.path, 'r', encoding='utf-8') as f:
            lines = f.read().splitlines()
        if has_header:
            if not lines:
                raise Exception('Empty file')
            head = lines[0].split(',')
            if len(head) != 2 or head[0] == '' or head[1] == '':
                raise Exception('Bad header')
            rows = lines[1:]
        else:
            rows = lines
        data = []
        if not rows:
            raise Exception('No data')
        for line in rows:
            parts = line.split(',')
            if len(parts) != 2:
                raise Exception('Bad line')
            a, b = parts[0].strip(), parts[1].strip()
            if a not in ('0','1') or b not in ('0','1') or a == b:
                raise Exception('Bad line')
            data.append([int(a), int(b)])
        return data

    class Calculations:
        def counts(self, data):
            h = sum(r[0] for r in data)
            t = sum(r[1] for r in data)
            return h, t
        def fractions(self, heads, tails):
            total = heads + tails
            if total == 0:
                return 0.0, 0.0
            return heads/total, tails/total

def main():
    if len(sys.argv) != 2:
        return
    try:
        r = Research(sys.argv[1])
        data = r.file_reader()
        print(data)
        c = Research.Calculations()
        h, t = c.counts(data)
        print(h, t)
        fh, ft = c.fractions(h, t)
        print(f'{fh:.4f} {ft:.4f}')
    except Exception:
        pass

if __name__ == '__main__':
    main()
