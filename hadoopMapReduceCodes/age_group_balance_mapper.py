#!/usr/bin/env python3
import sys

def age_group(age):
    if 18 <= age < 25:
        return "18-25"
    elif 25 <= age < 40:
        return "25-40"
    elif 40 <= age < 60:
        return "40-60"
    elif 60 <= age <= 80:
        return "60-80"
    elif age > 80:
        return "80+"
    else:
        return None

for line in sys.stdin:
    line = line.strip()
    if not line or line.startswith("age"):
        continue

    fields = line.split(',')
    try:
        age = int(fields[0])
        balance = float(fields[5])
    except:
        continue

    grp = age_group(age)
    if grp:
        print(f"{grp}\t{balance}")
