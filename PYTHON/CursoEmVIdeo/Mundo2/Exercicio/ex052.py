import os
os.system('cls')

primeiroTermo = int(input('Primeiro termo: '))
razao = int(input('Razão: '))

for primeiroTermo in range(1, 11):
    print(primeiroTermo * razao)