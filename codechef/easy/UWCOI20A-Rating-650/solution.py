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