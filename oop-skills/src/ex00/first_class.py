#!/usr/bin/env python3

def main():
    class Must_Read:
        file = 'data.csv'
        with open(file, 'r', encoding='utf-8') as f:
            print(f.read(), end='')

if __name__ == '__main__':
    main()
