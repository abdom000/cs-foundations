#!/bin/sh
(head -n 1 ../ex01/hh.csv && tail -n +2 ../ex01/hh.csv | LC_ALL=C  sort -t',' -k2,2 -k1,1) > hh_sorted.csv
