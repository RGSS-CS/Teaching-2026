from sys import stdin
input = stdin.readline

vowel = [97, 101, 105, 111, 117]
mid = [99, 103, 108, 114]

res = ""
for cs in input().strip():
    res += cs
    c = ord(cs)
    
    if c in vowel: continue
    else:
        if c <= mid[0]:
            res += 'a'
        elif c > mid[0] and c < mid[1]:
            res += 'e'
        elif c <= mid[1] and c > mid[0]:
            res += 'e'
        elif c > mid[1] and c < mid[2]:
            res += 'i'
        elif c <= mid[2] and c > mid[1]:
            res += 'i'
        elif c > mid[2] and c < mid[3]:
            res += 'o'
        elif c <= mid[3] and c > mid[2]:
            res += 'o'
        elif c > mid[3]:
            res += 'u'
        
    
    c += 1
    if c in vowel: c += 1
    res += chr(min(c, ord('z')))
    
print(res)
            
