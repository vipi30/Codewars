vocales = 'aeiouAEIOU'
v = 0
n = input() 
for i in range(len(n)):
    if n[i] in vocales: 
        v += 1
print(v)
