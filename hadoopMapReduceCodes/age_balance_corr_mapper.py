#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()
    if not line or line.startswith("age"):
        continue

    fields = line.split(',')
    try:
        age = float(fields[0])
        balance = float(fields[5])
    except:
        continue

    # emit a constant key so everything goes to one reducer
    print(f"corr\t{age},{balance}")
