#!/usr/bin/env python3

import sys 
current_key = None 
count = 0 

for line in sys.stdin:
    key,_ = line.strip().split('\t',1)
    if key != current_key and current_key is not None:
        # Output the count for the previous key
        print(f"{current_key}\t{count}")
        count = 0
    current_key = key
    count = count + 1

if current_key is not None:
    print(f"{current_key}\t{count}")