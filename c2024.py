h = input().split(':')
a = int(h[0])
b = int(h[1])+30

if b >= 60: 
    a += 1
    b = b-60
if b < 10: 
    b = '0'+str(b)

print(f'PELIGRO DE INUNDACION: Evita entrar a sotanos y bajos, evita desplazamientos y busca un lugar alto. La inundacion llegara a las {a}:{b}')
