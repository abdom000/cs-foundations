#!/usr/bin/env python3

import timeit
import random
from collections import Counter


def generate_random_values(size=1_000_000, start=0, end=100):
    """Generate a list with `size` random integers between start and end."""
    return [random.randint(start, end) for _ in range(size)]


def count_with_dict(values):
    """
    Create a dictionary where keys are numbers from 0 to 100
    and values are their counts in the list, using a manual loop.
    """
    counts = {i: 0 for i in range(101)}
    for v in values:
        if 0 <= v <= 100:
            counts[v] += 1
    return counts


def count_with_counter(values):
    """
    Create a dictionary where keys are numbers from 0 to 100
    and values are their counts in the list, using Counter.
    """
    c = Counter(values)
    return {i: c.get(i, 0) for i in range(101)}


def top10_with_dict(values):
    """
    Return a dict of the top ten most common numbers using
    the manual counting function.
    """
    counts = count_with_dict(values)
    top_items = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:10]
    return dict(top_items)


def top10_with_counter(values):
    """
    Return a dict of the top ten most common numbers using Counter.
    """
    c = Counter(values)
    return dict(c.most_common(10))


def main():
    try:
        values = generate_random_values()

        timer = timeit.default_timer

        start = timer()
        count_with_dict(values)
        my_function_time = timer() - start

        start = timer()
        count_with_counter(values)
        counter_time = timer() - start

        start = timer()
        top10_with_dict(values)
        my_top_time = timer() - start

        start = timer()
        top10_with_counter(values)
        counter_top_time = timer() - start

        print(f"my function: {my_function_time}")
        print(f"Counter: {counter_time}")
        print(f"my top: {my_top_time}")
        print(f"Counter's top: {counter_top_time}")

    except Exception:
        return


if __name__ == '__main__':
    main()