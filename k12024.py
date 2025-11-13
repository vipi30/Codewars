import sys 

read = iter(sys.stdin.read().split())
n = int(next(read))

lista = []
for i in range(n):
    #lista[i] = int(next(read))
    lista.append(int(next(read)))

lista.sort()
v, f = 0, 0 
for j in range(n): 
    if j % 2 == 0: 
        v += lista[j]
    else: 
        f += lista[j]
if v < f: 
    print('Vicente')
elif v == f: 
    print('Empate')
else: 
    print('Fermin')
