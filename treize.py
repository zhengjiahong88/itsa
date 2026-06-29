def f(card):
    point = int(card[1:]) - 1
    match card[0]:
        case 'S': return 39 + point
        case 'H': return 26 + point
        case 'D': return 13 + point
        case 'C': return point

def d(card):
    return 'CDHS'[card // 13] + str(card % 13 + 1)
t = int(input())
for _ in range(t):
    a = [d(c) for c in sorted([f(card) for card in input().split()])]
    a.reverse()
    print(' '.join(a))