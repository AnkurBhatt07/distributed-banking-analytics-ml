#!/usr/bin/env python
import sys

for line in sys.stdin:
    line = line.strip()
    if not line or line.startswith("age"):
        continue
    fields = line.split(',')
    poutcome = fields[15]
    try:
        duration = float(fields[13])
    except:
        continue
    print(f"{poutcome}\t{duration}")
