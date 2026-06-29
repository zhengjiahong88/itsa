import math

def f():
    n = int(input())
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0: return False
    return True

if f(): print("YES")
else: print("NO")