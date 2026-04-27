import os
os.system('cls')
tot = 0
numero = int(input('Numero: '))

for i in range (1, numero + 1):
    if numero % i == 0:
        tot += 1
        print('\033[32m', end=' ')
    else:
        print('\033[31m', end=' ')
        
    print(f'{i}', end='')

print()

if tot == 2: 
    print('\033[mPrimo')
else:
    print('\033[mNão Primo')
