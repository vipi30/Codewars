t = int(input())
for i in range(t):

    suma = 0
    n = int(input())

    for j in range(n): 
        line = input() 
        op = eval(line)

        if op >= 1: 
            suma += op 
        else: 
            suma += 1
    print(suma)
