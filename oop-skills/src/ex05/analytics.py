#!/usr/bin/env python3
import os
from random import randint

class Research:
    def __init__(self, path):
        self.path = path

    def file_reader(self, has_header=True):
        if not os.path.isfile(self.path):
            raise Exception('File not found')
        with open(self.path, 'r', encoding='utf-8') as f:
            lines = f.read().splitlines()
        if not lines:
            raise Exception('Empty file')
        rows = lines[1:] if has_header else lines
        if has_header:
            h = lines[0].split(',')
            if len(h) != 2 or h[0] == '' or h[1] == '':
                raise Exception('Bad header')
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
        heads = sum(r[0] for r in self.data)
        tails = sum(r[1] for r in self.data)
        return heads, tails

    def fractions(self, heads, tails):
        total = heads + tails
        return (heads / total if total else 0.0, tails / total if total else 0.0)

class Analytics(Calculations):
    def predict_random(self, num_steps):
        out = []
        for _ in range(num_steps):
            h = randint(0, 1)
            t = 1 - h
            out.append([h, t])
        return out

    def predict_last(self):
        return self.data[-1][:]

    def save_file(self, data, filename, ext):
      path = f'{filename}.{ext}'
      text = data if isinstance(data, str) else str(data)
      if not text.endswith('\n'):
          text += '\n'
      with open(path, 'w', encoding='utf-8') as f:
          f.write(text)
      return path
