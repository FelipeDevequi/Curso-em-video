import os
os.system('cls')

Numeros = []
for i in range(3):
    n = int(input('Digite um numero:'))
    Numeros.append(n)
    
print(f'Menor: {min(Numeros)}')
print(f'Maior: {max(Numeros)}')