#!/usr/bin/env python3

import sys 

current_job = None 
sum_balance = 0.0
count = 0


for line in sys.stdin:
    line=line.strip()
    job,balance_str = line.split("\t" , 1)
    balance = float(balance_str)

    if job!=current_job and current_job is not None:
        # Output the average balance for the previous job
        avg = sum_balance / count 
        print(f"{current_job}\t{avg:.2f}")
        sum_balance = 0.0
        count = 0

    current_job = job 
    sum_balance += balance
    count += 1

# Output the average balance for the last job
if current_job is not None and count > 0:
    avg = sum_balance / count 
    print(f"{current_job}\t{avg:.2f}")

