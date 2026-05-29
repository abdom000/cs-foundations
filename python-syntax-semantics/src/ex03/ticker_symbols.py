#!/usr/bin/env python3
import sys

def dicts():
    companies = {
        'Apple': 'AAPL',
        'Microsoft': 'MSFT',
        'Netflix': 'NFLX',
        'Tesla': 'TSLA',
        'Nokia': 'NOK'
    }
    stocks = {
        'AAPL': 287.73,
        'MSFT': 173.79,
        'NFLX': 416.90,
        'TSLA': 724.88,
        'NOK': 3.37
    }
    return companies, stocks

def main():
    args = sys.argv[1:]
    if len(args) != 1:
        return
    ticker = args[0].upper()
    companies, stocks = dicts()
    by_ticker = {v: k for k, v in companies.items()}
    if ticker not in by_ticker or ticker not in stocks:
        print('Unknown ticker')
        return
    print(f'{by_ticker[ticker]} {stocks[ticker]}')

if __name__ == '__main__':
    main()
