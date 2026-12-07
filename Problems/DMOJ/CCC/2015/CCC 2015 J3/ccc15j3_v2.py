from sys import stdin
input = stdin.readline
vowels = "aeiou"
c = input()

for ch in c:
    print(ch, end="")

    if ch not in vowels:
        if ch <= 'c':
            print ('a', end="")
        elif ch <= 'g':
            print('e', end="")
        elif ch <= 'l':
            print('i', end="")
        elif ch <= 'r':
            print('o', end="")
        else:
            print('u', end="")


        next_ch = chr(ord(ch) + 1)
        if ch == 'z':
            print('z', end="")
        elif next_ch not in vowels:
            print(next_ch, end="")
        else:
            print(chr(ord(ch)+2), end="")
