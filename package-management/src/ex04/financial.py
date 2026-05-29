#!/usr/bin/env python3
import sys
import time
import requests
from bs4 import BeautifulSoup

UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)

def _create_session():
    s = requests.Session()
    s.headers.update({
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
    })
    return s

def _fetch_financial_page(session, ticker):
    urls = [
        f"https://finance.yahoo.com/quote/{ticker}/financials/",
        f"https://finance.yahoo.com/quote/{ticker}/financials",
        f"https://finance.yahoo.com/quote/{ticker}/financials?p={ticker}",
        # textise fallback (fetches server-side, bypasses JS)
        f"https://r.jina.ai/http://finance.yahoo.com/quote/{ticker}/financials?p={ticker}",
    ]
    for url in urls:
        try:
            r = session.get(url, timeout=20)
            if r.status_code != 200:
                continue
            final_url = getattr(r, "url", url) or url
            low = r.text.lower()
            if ("consent.yahoo.com" in final_url) or ("guce.yahoo.com" in final_url):
                continue
            if "enable javascript" in low:
                continue
            if "not found" in low and "finance.yahoo.com" in final_url:
                continue
            return r.text
        except requests.RequestException:
            continue
    raise RuntimeError(f"Failed to fetch financial data for {ticker}. All URLs failed.")

def _parse_financial_data(html, field):
    soup = BeautifulSoup(html, "html.parser")
    target = field.strip().lower()

    # Strategy A: Yahoo’s table-ish DOM (if present)
    tables = soup.find_all("div", {"data-test": "fin-table"})
    if not tables:
        tables = soup.find_all("table")

    for table in tables:
        rows = table.find_all("tr")
        for row in rows:
            # header cell could be span/td/th depending on snapshot
            header_cell = row.find("td") or row.find("th") or row.find("span")
            if not header_cell:
                continue
            header_text = header_cell.get_text(strip=True).lower()
            if header_text == target:
                data_cells = row.find_all("td")[1:]  # skip header col
                values = []
                for cell in data_cells:
                    t = cell.get_text(strip=True)
                    if t and any(ch.isdigit() for ch in t):
                        values.append(t)
                if values:
                    if len(values) < 5:
                        values = values + [values[-1]] * (5 - len(values))
                    return tuple([field] + values[:5])

    # Strategy B: textise fallback – scan rows by lines/spans
    # Look for rows that start with the field name, then capture numbers
    rows_like = soup.find_all(["tr", "div", "span", "p"])
    for r in rows_like:
        txt = r.get_text(" ", strip=True)
        if not txt:
            continue
        low = txt.lower()
        # crude check: row starts with the label, before any colon/space
        head = low.split(":")[0]
        if target == head:
            # collect numeric-looking tokens in the element
            values = []
            for tok in txt.replace(",", " , ").split():
                tok = tok.strip()
                if any(c.isdigit() for c in tok) and any(c.isdigit() for c in tok.replace(",", "")):
                    # keep commas as they appear
                    if tok == ",":
                        continue
                    values.append(tok.rstrip(","))
            if values:
                if len(values) < 5:
                    values = values + [values[-1]] * (5 - len(values))
                return tuple([field] + values[:5])

    raise RuntimeError(f"Field '{field}' not found in financial data")

def financial_row(ticker, field):
    # REQUIRED by ex03: sleep for 5 seconds (ex04 will ask you to remove it for a second profiling run)
    time.sleep(5)
    session = _create_session()
    html = _fetch_financial_page(session, ticker)
    return _parse_financial_data(html, field)

def main():
    if len(sys.argv) != 3:
        raise RuntimeError("Usage: ./financial.py TICKER 'Field Name'")
    ticker = sys.argv[1]
    field = sys.argv[2]
    result = financial_row(ticker, field)
    print(result)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
