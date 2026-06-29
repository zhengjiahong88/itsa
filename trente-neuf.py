for _ in range(int(input())):
    s = sorted(list(map(int, input().split())))
    if s[0] >= 60 or sum(s) >= 220: print("P")
    elif (s[1] < 60 and s[-1] < 80) or s[-1] < 60: print('F')
    else: print('M')