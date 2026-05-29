#!/usr/bin/env python3

def tuples_data():
    return [
        ('Russia', '25'),
        ('France', '132'),
        ('Germany', '132'),
        ('Spain', '178'),
        ('Italy', '162'),
        ('Portugal', '17'),
        ('Finland', '3'),
        ('Hungary', '2'),
        ('The Netherlands', '28'),
        ('The USA', '610'),
        ('The United Kingdom', '95'),
        ('China', '83'),
        ('Iran', '76'),
        ('Turkey', '65'),
        ('Belgium', '34'),
        ('Canada', '28'),
        ('Switzerland', '26'),
        ('Brazil', '25'),
        ('Austria', '14'),
        ('Israel', '12'),
    ]

def build_dict():
    d = {}
    for country, num in tuples_data():
        d[country] = int(num)
    return d

def show_sorted(d):
    for country, _ in sorted(d.items(), key=lambda kv: (-kv[1], kv[0])):
        print(country)

def main():
    show_sorted(build_dict())

if __name__ == '__main__':
    main()
