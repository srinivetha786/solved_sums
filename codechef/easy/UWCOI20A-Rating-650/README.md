# UWCOI20A - Rating 650

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Find maximum in an Array

Given a list of $N$ integers, representing height of mountains. Find the height of the tallest mountain.

### Input:
- First line will contain $T$, number of testcases. Then the testcases follow.
- The first line in each testcase contains one integer, $N$.
- The following line contains $N$ space separated integers: the height of each mountains.
### Output:

For each testcase, output one line with one integer: the height of the tallest mountain for that test case.

### Constraints
- $1 \leq T \leq 10$
- $1 \leq N \leq 100000$
- $0 \leq$ height of each mountain $\leq 10^9$
### Sample 1:
Input
Output
```
1
5
4 7 6 3 1
```
```
7
```

## Solution

**Language:** Python  
**Runtime:** 0.14 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T17:37:00.192Z  

```py
# cook your dish here
import sys

data = list(map(int, sys.stdin.read().split()))

t = data[0]
index = 1

for i in range(t):
    n = data[index]
    index += 1

    elements = data[index:index+n]
    index += n

    maximum = elements[0]

    for j in elements:
        if j > maximum:
            maximum = j

    print(maximum)
```

---

[View on CodeChef](https://www.codechef.com/problems/UWCOI20A)