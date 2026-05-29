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
    s = args[0]
    parts = s.split(',')
    cleaned = []
    for p in parts:
        t = p.strip()
        if t == '':
            return
        cleaned.append(t)

    companies, stocks = dicts()
    ticker_to_company = {v.upper(): k for k, v in companies.items()}
    lc_ticker_to_upper = {t.lower(): t for t in ticker_to_company.keys()}
    lc_company_to_name = {k.lower(): k for k in companies.keys()}

    for t in cleaned:
        l = t.lower()
        if l in lc_ticker_to_upper:
            up = lc_ticker_to_upper[l]
            if up in stocks:
                print(f'{up} is a ticker symbol for {ticker_to_company[up]}')
            else:
                print(f'{t} is an unknown company or an unknown ticker symbol')
        elif l in lc_company_to_name:
            name = lc_company_to_name[l]
            price = stocks[companies[name]]
            print(f'{name} stock price is {price}')
        else:
            print(f'{t} is an unknown company or an unknown ticker symbol')

if __name__ == '__main__':
    main()
