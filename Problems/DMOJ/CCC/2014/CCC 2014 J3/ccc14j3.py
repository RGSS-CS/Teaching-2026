# CCC '14 J3 - Double Dice
from sys import stdin
input = stdin.readline

A,D = 100,100
for i in range(int(input())):
    a,d = map(int, input().split())
    
    if a>d: D -= a
    elif a<d: A -= d

print(A)
print(D)
