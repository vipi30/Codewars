import sys 

read = iter(sys.stdin.read().split())

salida = []
while True: 
    try: 
        s = next(read)
    except StopIteration: 
        break
    
    v = s[::-1]
    salida.append(v)

print(' '.join(salida))
