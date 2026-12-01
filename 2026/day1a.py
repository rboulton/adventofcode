data = open("input1.txt").read()
data_ = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""
data = data.strip().split('\n')
data = list(map(int, data))

from collections import Counter
from functools import reduce

print(reduce(
    lambda x, y: x * y,
    (v[0] for v in sorted(Counter(data).items(), key=lambda x: x[1], reverse=False)[:3]),
    1
))
