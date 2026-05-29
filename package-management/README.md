# Python Package Management

## Summary
Exercises in Python virtual environments, pip packaging, web scraping with external libraries, performance profiling, and unit testing with pytest.

## Topics Covered
- Virtual environment creation and management
- pip install, freeze, and requirements files
- Web scraping with requests and BeautifulSoup
- Profiling with cProfile
- Unit testing with pytest and monkeypatch

## Workflow
1. Detect active virtual environment (`ex00`)
2. Install packages and render charts with termgraph (`ex01`)
3. Automate venv setup, install, freeze, and archive (`ex02`)
4. Scrape Yahoo Finance financial data with requests + BeautifulSoup (`ex03`)
5. Profile and enhance the scraper; compare implementations (`ex04`)
6. Write pytest tests with mocked HTTP responses (`ex05`)

## Tools and Languages
- Python 3, pip, venv
- requests, BeautifulSoup, pytest, termgraph

## Project Structure
```
package-management/
  src/
    ex00/  venv.py                   — virtual env detection
    ex01/  pies_bars.sh, pies_bars.dat — termgraph chart
    ex02/  librarian.py, requirements.in, requirements.txt — venv automation
    ex03/  financial.py              — Yahoo Finance scraper
    ex04/  financial.py, financial_enhanced.py, profiling-*.txt — profiling
    ex05/  financial_test.py         — pytest unit tests
```

## Key Learning Points
- Reproducible environments with requirements files
- Scraping dynamic sites with session management and fallback URLs
- Identifying performance bottlenecks via profiling output
- Writing testable code and mocking external dependencies

## Notes
The `financial.py` exercises scrape live data from Yahoo Finance and include a mandatory 5-second delay. Profiling files show real output from cProfile analysis.
