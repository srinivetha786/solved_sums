t = int(input())

while t > 0:
    n = int(input())
    a = list(map(int, input().split()))

    a = sorted(set(a))

    print(a[-1] + a[-2])

    t -= 1