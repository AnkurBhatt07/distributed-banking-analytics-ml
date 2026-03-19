#!/usr/bin/env python3
import sys

current_group = None
total_balance = 0.0
count = 0

for line in sys.stdin:
    group, balance = line.strip().split('\t')
    balance = float(balance)

    if group != current_group and current_group is not None:
        print(f"{current_group}\t{total_balance / count}")
        total_balance = 0.0
        count = 0

    current_group = group
    total_balance += balance
    count += 1

if current_group is not None:
    print(f"{current_group}\t{total_balance / count}")
