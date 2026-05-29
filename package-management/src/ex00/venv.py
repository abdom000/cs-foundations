#!/usr/bin/env python3
import os

def main():
    path = os.environ.get('VIRTUAL_ENV')
    print(f'Your current virtual env is {path}')

if __name__ == '__main__':
    main()
