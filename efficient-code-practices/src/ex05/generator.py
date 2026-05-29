#!/usr/bin/env python3

import sys
import resource


def read_lines_generator(file_path):
    """Yield one line at a time from the file."""
    with open(file_path, 'r') as f:
        for line in f:
            yield line


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <path_to_ratings.csv>", file=sys.stderr)
        sys.exit(1)

    file_path = sys.argv[1]

    try:
        for line in read_lines_generator(file_path):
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