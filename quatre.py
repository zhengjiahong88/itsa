def get():
    h, m = map(int, input().split())
    return 60 * h + m

def f():
    start = get()
    end = get()
    t = (end - start) // 30
    if t < 0: end += 48
    m = 30 * t
    t -= 4
    if t <= 0: return m
    m += 10 * t
    t -= 4
    if t <= 0: return m
    return m + 20 * t

print(f())