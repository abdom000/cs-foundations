#!/usr/bin/env python3

import timeit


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


def main():
    emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com',
              'anna@live.com', 'philipp@gmail.com']

    emails = emails * 5

    loop_time = timeit.timeit(
        lambda: loop_approach(emails),
        number=90000000
    )

    comprehension_time = timeit.timeit(
        lambda: list_comprehension_approach(emails),
        number=90000000
    )

    if comprehension_time <= loop_time:
        print("it is better to use a list comprehension")
    else:
        print("it is better to use a loop")

    times = sorted([loop_time, comprehension_time])
    print(f"{times[0]} vs {times[1]}")


if __name__ == '__main__':
    main()
