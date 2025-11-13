n = input()

letras = {0:'T', 1:'R', 2:'W', 3:'A', 4:'G', 5:'M', 6:'Y', 7:'F', 8:'P', 9:'D', 10:'X', 11:'B', 12:'N', 13:'J', 14:'Z', 15:'S', 16:'Q', 17:'V', 18:'H', 19:'L', 20:'C', 21:'K', 22:'E'}

l = n.replace(n[-1], '')
nn = int(l) % 23
value = letras[nn]

if value == n[-1]: 
    print('Si')
else: 
    print('No')
