qwerty = [
    "~!@#$%^&*()_+",
    "`1234567890-=",
    "QWERTYUIOP{}|",
    "qwertyuiop[]\\",
    "ASDFGHJKL:\"",
    "asdfghjkl;'",
    "ZXCVBNM<>?",
    "zxcvbnm,./"
]
def f(letter):
    for string in qwerty:
        p = False
        for char in list(string):
            if p: return char
            if letter == char: p = True
        if p: return letter
print(''.join([f(letter).lower() for letter in list(input())]))