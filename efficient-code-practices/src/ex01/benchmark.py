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


def map_approach(emails):
    """Filter Gmail addresses using map()."""
    mapped = map(lambda e: e if e.endswith('@gmail.com') else None, emails)
    return [email for email in mapped if email is not None]


def main():
    emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com',
              'anna@live.com', 'philipp@gmail.com']

    emails = emails * 5

    repetitions = 90000000

    loop_time = timeit.timeit(
        lambda: loop_approach(emails),
        number=repetitions
    )

    comprehension_time = timeit.timeit(
        lambda: list_comprehension_approach(emails),
        number=repetitions
    )

    map_time = timeit.timeit(
        lambda: map_approach(emails),
        number=repetitions
    )

    times = {
        "loop": loop_time,
        "list_comprehension": comprehension_time,
        "map": map_time,
    }

    best = min(times, key=times.get)
    if best == "loop":
        print("it is better to use a loop")
    elif best == "list_comprehension":
        print("it is better to use a list comprehension")
    else:
        print("it is better to use a map")

    sorted_times = sorted(times.values())
    print(f"{sorted_times[0]} vs {sorted_times[1]} vs {sorted_times[2]}")


if __name__ == '__main__':
    main()
