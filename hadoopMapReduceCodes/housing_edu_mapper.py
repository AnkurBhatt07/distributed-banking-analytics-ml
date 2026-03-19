#!/usr/bin/env python3

import sys 

for line in sys.stdin:
    line = line.strip()
    if not line or line.startswith("age"):
        continue 
    fields = line.split(",")
    education = fields[3]  # housing load field
    loan = fields[6]

    print(f"{education}{loan}\t1")
    