r = float(input())
n = int(input())
p = int(input())
m = 0
for i in range(n):
    m += p
    m += m * r
print(int(m))