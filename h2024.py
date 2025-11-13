t = int(input())
for i in range(t): 
    rgb = input()
    r = int(rgb[1:3], 16)
    g = int(rgb[3:5],16)
    b = int(rgb[5:7], 16)
    print(f'rgb({r}, {g}, {b})')
