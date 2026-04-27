import os
os.system('cls')


soma = 0
for i in range(1, 7):
    n = int(input('Numero: '))
    if n % 2 == 0:
        soma += n
    
print(soma)