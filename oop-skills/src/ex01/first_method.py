#!/usr/bin/env python3

class Research:
    def file_reader(self):
        with open('data.csv', 'r', encoding='utf-8') as f:
            return f.read()

def main():
    try:
        r = Research()
        print(r.file_reader(), end='')
    except Exception:
        pass

if __name__ == '__main__':
    main()
