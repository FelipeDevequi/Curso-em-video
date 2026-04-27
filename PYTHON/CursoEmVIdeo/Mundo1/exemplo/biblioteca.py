from math import floor, sqrt, ceil
from os import system
system('cls')

num = int(input('Numero: '))

raiz = sqrt(num)
print(f'a raiz de {num} = {ceil(raiz):.2f}') #arredonda para cima
print(f'a raiz de {num} = {floor(raiz):.2f}') #arredonda para baixo