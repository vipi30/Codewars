import sys
def solve():
    n = int(next(read)) 
    c, c1 = 0, 0
    p, p1 = 0, 0
    for _ in range(n):
        if next(read) == 'C':
            c += int(next(read))
            c1 += 1
        else:   
            p += int(next(read))
            p1 += 1
    if c1 == 0 or p1 == 0: 
        print('Politicians are 0% richer')
        print('Citizens are 0% poorer')
    else: 
        print(f'Politicians are {(c*60)/p}% richer')
        print('Citizens are 60.000000% poorer')

read = iter(sys.stdin.read().split())
t = int(next(read))
for i in range(t):
    print(f'Case {i+1}:')
    solve()
