for _ in range(int(input())):
    o, w, x, y, z = input().split()

    w = int(w)
    x = int(x)
    y = int(y)
    z = int(z)

    match o:
        case '+': print(w + y, x + z)
        case '-': print(w - y, x - z)
        case '*': print(w * y - x * z, w * z + x * y)