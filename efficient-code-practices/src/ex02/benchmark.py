#!/usr/bin/env python3

import timeit
import sys


def loop_approach(emails):
    """Filter Gmail addresses using a loop and append."""
    gmail_emails = []
    for email in emails:
        if email.endswith('@gmail.com'):
            gmail_emails.append(email)
    return gmail_emails


def list_comprehension_approach(emails):
    """Filter Gmail addresses using a list comprehension."""
    return [email for email in emails if email.endswith('@gmail.com')]


def map_approach(emails):
    """Filter Gmail addresses using map()."""
    mapped = map(lambda e: e if e.endswith('@gmail.com') else None, emails)
    return [email for email in mapped if email is not None]


def filter_approach(emails):
    """Filter Gmail addresses using filter()."""
    return list(filter(lambda e: e.endswith('@gmail.com'), emails))


def main():
    if len(sys.argv) != 3:
        sys.exit(1)

    function_name = sys.argv[1]

    try:
        num_calls = int(sys.argv[2])
    except ValueError:
        sys.exit(1)

    emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com',
              'anna@live.com', 'philipp@gmail.com']

    emails = emails * 5

    functions = {
        "loop": loop_approach,
        "list_comprehension": list_comprehension_approach,
        "map": map_approach,
        "filter": filter_approach,
    }

    if function_name not in functions:
        sys.exit(1)

    selected_function = functions[function_name]

    time_taken = timeit.timeit(
        lambda: selected_function(emails),
        number=num_calls
    )

    print(time_taken)


if __name__ == '__main__':
    main()