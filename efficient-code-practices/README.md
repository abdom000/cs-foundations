# Efficient Code Practices

## Summary
Benchmarking exercises that compare the performance of different Python constructs: loops versus comprehensions versus map versus filter, reduce versus loops, Counter versus manual counting, and generators versus eager file loading.

## Topics Covered
- Microbenchmarking with timeit
- List comprehensions vs map vs filter vs loops
- reduce vs explicit loops
- collections.Counter vs manual dict counting
- Generator functions and lazy evaluation
- Memory profiling with the resource module

## Workflow
- `ex00`: Compare loop vs list comprehension
- `ex01`: Compare loop vs comprehension vs map
- `ex02`: Add filter to the comparison (CLI-driven)
- `ex03`: Benchmark loop vs reduce for sum of squares
- `ex04`: Compare manual dict vs Counter for frequency counting
- `ex05`: Compare generator (lazy) vs readlines (eager) memory usage on large files

## Tools and Languages
- Python 3
- timeit, collections.Counter, resource

## Project Structure
```
efficient-code-practices/
  src/
    ex00/  benchmark.py    — loop vs comprehension
    ex01/  benchmark.py    — loop vs comprehension vs map
    ex02/  benchmark.py    — loop vs comprehension vs map vs filter
    ex03/  benchmark.py    — loop vs reduce
    ex04/  benchmark.py    — dict vs Counter
    ex05/  generator.py, ordinary.py — lazy vs eager file reading
```

## Key Learning Points
- List comprehensions are consistently faster than manual loops
- map and filter add overhead for simple filtering tasks
- Counter is optimized for frequency counting over manual dicts
- Generators drastically reduce memory footprint for large files

## Notes
Timing results vary by platform and Python version. The benchmarks use `timeit` with high repetition counts for statistical reliability.
