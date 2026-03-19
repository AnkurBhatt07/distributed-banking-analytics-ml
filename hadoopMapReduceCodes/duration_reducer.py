#!/usr/bin/env python
import sys

current_key = None
sum_dur = 0.0
count = 0

for line in sys.stdin:
    key, dur_str = line.strip().split('\t', 1)
    dur = float(dur_str)
    if key != current_key and current_key is not None:
        avg = sum_dur / count
        print(f"{current_key}\t{avg:.2f}")
        sum_dur = 0.0
        count = 0
    current_key = key
    sum_dur += dur
    count += 1

if current_key is not None and count > 0:
    avg = sum_dur / count
    print(f"{current_key}\t{avg:.2f}")
