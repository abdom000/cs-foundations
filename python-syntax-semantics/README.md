# Python Syntax and Semantics

## Summary
Nine progressive exercises exploring Python fundamentals: data types, file I/O and CSV parsing, dictionary manipulation, set operations, string processing, and implementing a Caesar cipher.

## Topics Covered
- Python data types and type introspection
- Manual CSV parsing and TSV conversion
- Dictionary construction, lookup, and inversion
- Set operations (union, difference)
- String manipulation and character encoding
- Command-line argument handling

## Workflow
Exercises progress from basic data type awareness (`ex00`) through file reading (`ex01`), dictionary lookups (`ex02`–`ex06`), set-based marketing list generation (`ex07`), template string formatting (`ex08`), and a Caesar cipher implementation (`ex09`).

## Tools and Languages
- Python 3

## Project Structure
```
python-syntax-semantics/
  src/
    ex00/  data_types.py        — type introspection
    ex01/  read_and_write.py     — CSV→TSV converter
    ex02/  stock_prices.py       — company→price lookup
    ex03/  ticker_symbols.py     — ticker→company lookup
    ex04/  to_dictionary.py      — tuple list → dict
    ex05/  all_stocks.py         — combined ticker/company CLI
    ex06/  dict_sorter.py        — multi-key dict sorting
    ex07/  marketing.py          — set-based email filtering
    ex08/  letter_starter.py     — employee welcome letter
    ex09/  caesar.py             — Caesar cipher encode/decode
```

## Key Learning Points
- Python's built-in data types and their properties
- Reading and writing structured text files
- Dictionary patterns: lookup, inversion, grouping, sorting
- Set arithmetic for list filtering
- String character shifting and encoding detection

## Notes
No external libraries are used. All exercises run with the Python 3 standard library.
