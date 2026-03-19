#!/usr/bin/env python3

import sys 

for line in sys.stdin:
    line = line.strip()
    if not line or line.startswith("age"):
        continue # Skip empty lines and header

    fields = line.split(",")
    month = fields[10]
    status = fields[-1] 

    print(f"{month},{status}\t1")



