n = int(input())
if n < 0: n += 256
a = []
for i in range(8):
    a.append(n % 2)
    n //= 2
a.reverse()
print(''.join(a))
