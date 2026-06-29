a = input()
b = input()
c = 0
for i in range(len(b) - len(a) + 1):
    if b[i:i + len(a)] == a: c += 1
print(c)