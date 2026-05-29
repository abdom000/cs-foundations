#!/usr/bin/env python3

import timeit
import sys
from functools import reduce


def loop_approach(n: int) -> int:
    """Calculate sum of squares from 1 to n using a loop."""
    total = 0
    for i in range(1, n + 1):
        total += i * i
    return total


def reduce_approach(n: int) -> int:
    """Calculate sum of squares from 1 to n using reduce()."""
    return reduce(lambda acc, x: acc + x * x, range(1, n + 1), 0)


def main():
 
    if len(sys.argv) != 4:
        sys.exit(1)

    func_name = sys.argv[1]

    try:
        num_calls = int(sys.argv[2])
        n = int(sys.argv[3])
    except ValueError:
        sys.exit(1)

    functions = {
        "loop": loop_approach,
        "reduce": reduce_approach,
    }

    if func_name not in functions:
        sys.exit(1)

    func = functions[func_name]

    time_taken = timeit.timeit(
        lambda: func(n),
        number=num_calls
    )

    print(time_taken)


if __name__ == '__main__':
    main()