import os
os.system('cls') 

print('===== Sequência de Fibonacci =====')

qntd = int(input('Digite a quantidade de termos: '))

n1 = 0
n2 = 1
contador = 0

print('Sequência:', end=' ')

while contador < qntd:
    print(n1, end=' ')
    n3 = n1 + n2
    n1 = n2
    n2 = n3
    contador += 1

print('\nFim da sequência!')
