#!/bin/sh
head -n 1 ../ex02/hh_sorted.csv > hh_positions.csv
python3 - <<'PY' >> hh_positions.csv
import sys,csv,re
def q(s): return '"'+s.replace('"','""')+'"'
with open("../ex02/hh_sorted.csv", newline='', encoding='utf-8') as f:
    r=csv.reader(f); next(r)
    for row in r:
        name=row[2]; found=[]
        for pat,label in [(r'(?i)\bjunior\b','Junior'),(r'(?i)\bmiddle\b','Middle'),(r'(?i)\bsenior\b','Senior')]:
            m=re.search(pat,name)
            if m: found.append((m.start(),label))
        new_name='/'.join(lbl for _,lbl in sorted(found)) if found else '-'
        out=[q(row[0]),q(row[1]),q(new_name),row[3].lower(),q(row[4])]
        sys.stdout.write(','.join(out)+'\n')
PY
