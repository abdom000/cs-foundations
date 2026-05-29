#!/usr/bin/env python3
import sys

def main():
    companies = {
        'Apple': 'AAPL',
        'Microsoft': 'MSFT',
        'Netflix': 'NFLX',
        'Tesla': 'TSLA',
        'Nokia': 'NOK',
    }
    prices = {
        'AAPL': 287.73,
        'MSFT': 173.79,
        'NFLX': 416.90,
        'TSLA': 724.88,
        'NOK': 3.37,
    }
    if len(sys.argv) != 2:
        return
    name = sys.argv[1].strip()
    ticker = None
    for comp, tick in companies.items():
        if comp.lower() == name.lower():
            ticker = tick
            break
    if ticker is None or ticker not in prices:
        print("Unknown company")
        return
    print(f"{prices[ticker]:.2f}")

if __name__ == '__main__':
    main()
