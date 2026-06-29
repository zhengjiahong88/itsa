r, c = map(int, input().split())
a = [input().split() for _ in range(r)]
for i in range(c): print(' '.join([a[j][i] for j in range(r)]))