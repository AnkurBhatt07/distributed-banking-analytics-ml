#!/usr/bin/env python3
import sys
import math

n = 0
sum_x = sum_y = sum_x2 = sum_y2 = sum_xy = 0.0

for line in sys.stdin:
    _, values = line.strip().split('\t')
    age, balance = map(float, values.split(','))

    n += 1
    sum_x += age
    sum_y += balance
    sum_x2 += age ** 2
    sum_y2 += balance ** 2
    sum_xy += age * balance

numerator = n * sum_xy - (sum_x * sum_y)
denominator = math.sqrt(
    (n * sum_x2 - sum_x ** 2) *
    (n * sum_y2 - sum_y ** 2)
)

if denominator != 0:
    corr = numerator / denominator
    print(f"pearson_correlation\t{corr}")
else:
    print("pearson_correlation\tundefined")
