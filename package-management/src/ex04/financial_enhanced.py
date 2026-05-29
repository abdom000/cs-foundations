#!/usr/bin/env python3
import sys
import time
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
from bs4 import BeautifulSoup

UA = ('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) '
      'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')

def _get(url, timeout=15):
    req = Request(url, headers={
        'User-Agent': UA,
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
    })
    with urlopen(req, timeout=timeout) as r:
        return r.read().decode('utf-8', errors='ignore')

def _fetch_html(ticker):
    urls = [
        f'https://finance.yahoo.com/quote/{ticker}/financials/',
        f'https://finance.yahoo.com/quote/{ticker}/financials',
        f'https://finance.yahoo.com/quote/{ticker}/financials?p={ticker}',
        f'https://r.jina.ai/http://finance.yahoo.com/quote/{ticker}/financials?p={ticker}',
    ]
    last_err = None
    for u in urls:
        try:
            html = _get(u, 20)
            low = html.lower()
            if ('consent.yahoo.com' in low) or ('guce.yahoo.com' in low) or ('enable javascript' in low):
                continue
            return html
        except Exception as e:
            last_err = e
            continue
    raise RuntimeError(f"Failed to fetch financial data for {ticker}. All URLs failed.")

def _parse_field(html, field):
    soup = BeautifulSoup(html, 'html.parser')
    target = field.strip().lower()
    tables = soup.find_all('div', {'data-test': 'fin-row'}) or soup.find_all('tr')
    for row in tables:
        txt = row.get_text(" ", strip=True).lower()
        if not txt:
            continue
        if target in txt.split(':')[0]:
            cells = row.find_all(['td','span'])
            values = []
            for c in cells:
                t = c.get_text(strip=True)
                if any(ch.isdigit() for ch in t):
                    values.append(t)
            if values:
                values = values[:5] if len(values) >= 5 else (values + [values[-1]]*(5-len(values)))
                return tuple([field] + values)
    raise RuntimeError(f"Field '{field}' not found in financial data")

def financial_row(ticker, field):
    html = _fetch_html(ticker)
    return _parse_field(html, field)

def main():
    if len(sys.argv) != 3:
        raise RuntimeError("Usage: ./financial_enhanced.py TICKER 'Field Name'")
    print(financial_row(sys.argv[1], sys.argv[2]))

if __name__ == '__main__':
    main()
