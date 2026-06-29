n, a1, a2, a3 = map(int, input().split(','))
n -= a1 * 15 + a2 * 20 + a3 * 30
if n < 0: print(0)
else:
    b50 = n // 50
    n %= 50
    b5 = n // 5
    n %= 5
    print(f"{n},{b5},{b50}")