#!/usr/bin/env python3
import sys
from random import randint

class Research:
    def __init__(self, path):
        self.path = path

    def file_reader(self, has_header=True):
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
        if not rows:
            raise Exception('No data')
        data = []
        for line in rows:
            parts = line.split(',')
            if len(parts) != 2:
                raise Exception('Bad line')
            a, b = parts[0].strip(), parts[1].strip()
            if a not in ('0', '1') or b not in ('0', '1') or a == b:
                raise Exception('Bad line')
            data.append([int(a), int(b)])
        return data

class Calculations:
    def __init__(self, data):
        self.data = data

    def counts(self):
        h = sum(r[0] for r in self.data)
        t = sum(r[1] for r in self.data)
        return h, t

    def fractions(self, heads, tails):
        total = heads + tails
        if total == 0:
            return 0.0, 0.0
        return heads / total, tails / total

class Analytics(Calculations):
    def predict_random(self, n):
        out = []
        for _ in range(n):
            v = randint(0, 1)
            out.append([1, 0] if v == 1 else [0, 1])
        return out

    def predict_last(self):
        if not self.data:
            raise Exception('No data')
        return self.data[-1]

def main():
    if len(sys.argv) != 2:
        return
    try:
        r = Research(sys.argv[1])
        data = r.file_reader()
        print(data)
        a = Analytics(data)
        h, t = a.counts()
        print(h, t)
        fh, ft = a.fractions(h, t)
        print(f'{fh:.4f} {ft:.4f}')
        preds = a.predict_random(3)
        print(preds)
        last = a.predict_last()
        print(last)
    except Exception:
        pass

if __name__ == '__main__':
    main()
