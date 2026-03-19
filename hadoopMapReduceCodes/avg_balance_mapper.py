#!/usr/bin/env python3

import sys 

for line in sys.stdin:
    line = line.strip()
    if not line or line.startswith("age"):
        continue 

    fields = line.split(",")
    job = fields[1]
    try:
        balance = float(fields[5])
    except:
        continue 

    print(f"{job}\t{balance}")