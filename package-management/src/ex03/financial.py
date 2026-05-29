#!/usr/bin/env python3
import sys
import time
import requests
from bs4 import BeautifulSoup

def _create_session():
    """Create a requests session with proper headers"""
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
    })
    return session

def _fetch_financial_page(session, ticker):
    """Fetch the financial page HTML for given ticker"""
    urls = [
        f'https://finance.yahoo.com/quote/{ticker}/financials/',
        f'https://finance.yahoo.com/quote/{ticker}/financials',
        f'https://finance.yahoo.com/quote/{ticker}/financials?p={ticker}',
    ]
    
    for url in urls:
        try:
            response = session.get(url, timeout=15)
            if response.status_code == 200:
                # Check if we got blocked or redirected to consent page
                if 'consent.yahoo.com' in response.url or 'guce.yahoo.com' in response.url:
                    continue
                if 'enable javascript' in response.text.lower():
                    continue
                return response.text
        except requests.RequestException:
            continue
    
    raise RuntimeError(f"Failed to fetch financial data for {ticker}. All URLs failed.")

def _parse_financial_data(html, field):
    """Parse financial data from HTML and extract the requested field"""
    soup = BeautifulSoup(html, 'html.parser')
    
    # Look for financial tables
    tables = soup.find_all('div', {'data-test': 'fin-table'})
    if not tables:
        tables = soup.find_all('table')
    
    target_field = field.lower().strip()
    
    for table in tables:
        # Find all rows in the table
        rows = table.find_all('tr')
        
        for row in rows:
            # Get the first cell which should contain the field name
            header_cell = row.find('td') or row.find('th') or row.find('span')
            if not header_cell:
                continue
                
            header_text = header_cell.get_text(strip=True).lower()
            
            # Check if this row matches our target field
            if header_text == target_field:
                # Extract all data cells from this row
                data_cells = row.find_all('td')[1:]  # Skip the first cell (header)
                values = []
                
                for cell in data_cells:
                    text = cell.get_text(strip=True)
                    # Only take meaningful numeric values
                    if text and any(c.isdigit() for c in text):
                        values.append(text)
                
                if len(values) >= 5:
                    return tuple([field] + values[:5])
                elif values:
                    # If we have some values but less than 5, pad with available data
                    padded_values = values + [values[-1]] * (5 - len(values))
                    return tuple([field] + padded_values[:5])
    
    raise RuntimeError(f"Field '{field}' not found in financial data")

def financial_row(ticker, field):
    """Get financial row data for given ticker and field"""
    # Sleep for 5 seconds as required
    time.sleep(5)
    
    session = _create_session()
    html = _fetch_financial_page(session, ticker)
    return _parse_financial_data(html, field)

def main():
    """Main function to handle command line execution"""
    if len(sys.argv) != 3:
        raise RuntimeError("Usage: ./financial.py TICKER 'Field Name'")
    
    ticker = sys.argv[1]
    field = sys.argv[2]
    
    result = financial_row(ticker, field)
    print(result)

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
