#!/usr/bin/env python3
import sys

def main():
    if len(sys.argv) != 1 + 1:
        return
    email = sys.argv[1].strip().lower()
    with open('employees.tsv', 'r', encoding='utf-8') as f:
        next(f, None)
        for line in f:
            name, surname, mail = line.rstrip('\n').split('\t')
            if mail.lower() == email:
                print(f"Dear {name}, welcome to our team! We are sure that it will be a pleasure to work with you. That's a precondition for the professionals that our company hires.")
                return

if __name__ == '__main__':
    main()
