import os
os.system('cls')

contg = 0
valorfinal = 0
n = 0

while n != 999:
    if n != 999:
        n = int(input('Digite um valor: '))
        contg += 1
        valorfinal += n

print(f'Total de numeros digitados: {contg}')
print(f'Soma de todos numeros digitados: {valorfinal}')