#!/usr/bin/env python3

def parse_csv_line(line):
    out = []
    field = []
    i = 0
    n = len(line)
    in_quote = False
    while i < n:
        ch = line[i]
        if ch == '"':
            if in_quote and i + 1 < n and line[i + 1] == '"':
                field.append('"')
                i += 2
                continue
            in_quote = not in_quote
            i += 1
            continue
        if ch == ',' and not in_quote:
            out.append(''.join(field))
            field = []
            i += 1
            continue
        if ch == '\r':
            i += 1
            continue
        field.append(ch)
        i += 1
    out.append(''.join(field))
    return out

def to_tsv_field(s):
    if ('"' in s) or ('\t' in s) or ('\n' in s) or ('\r' in s):
        return '"' + s.replace('"', '""') + '"'
    return s

def convert_csv_to_tsv(src, dst):
    with open(src, 'r', encoding='utf-8') as fin, open(dst, 'w', encoding='utf-8', newline='') as fout:
        for line in fin:
            fields = parse_csv_line(line.rstrip('\n'))
            fout.write('\t'.join(to_tsv_field(f) for f in fields) + '\n')

def main():
    convert_csv_to_tsv('ds.csv', 'ds.tsv')

if __name__ == '__main__':
    main()
