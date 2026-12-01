import math
from collections import Counter

# Part 1:

with open("input.txt", "r") as f:
    data = f.read().split()

most_common = Counter(data).most_common(3)

print(most_common)

product = math.prod(int(item[0]) for item in most_common)

print(f"Product: {product}")


# Part 2:

least_common = Counter(data).most_common()[::-1][:3]

print(f"Least common: {least_common}")

least_product = math.prod(int(item[0]) for item in least_common)

print(f"Least Product: {least_product}")

