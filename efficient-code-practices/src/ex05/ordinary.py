#!/usr/bin/env python3

import sys
import resource


def read_lines(file_path):
    """Read all lines from the file into a list and return it."""
    with open(file_path, 'r') as f:
        return f.readlines()


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <path_to_ratings.csv>", file=sys.stderr)
        sys.exit(1)

    file_path = sys.argv[1]

    try:
        lines = read_lines(file_path)

        for line in lines:
            pass

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    usage = resource.getrusage(resource.RUSAGE_SELF)
    peak = usage.ru_maxrss

    if sys.platform == 'darwin':
        peak_memory_gb = peak / (1024 ** 3)
    else:
        peak_memory_gb = peak / (1024 ** 2)

    total_time = usage.ru_utime + usage.ru_stime

    print(f"Peak Memory Usage = {peak_memory_gb:.3f} GB")
    print(f"User Mode Time + System Mode Time = {total_time:.2f}s")