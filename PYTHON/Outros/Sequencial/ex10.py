import os
import math
os.system('cls')

int1 = int(input('Numero INTEIRO 1: '))
int2 = int(input('Numero INTEIRO 2: '))
real = float(input(f'Numero REAL: '))

r1= (int1 * 2) + (int2 / 2)
r2= (int1 * 3) + real
r3= math.pow(real, 3) #math.pow(numero, exponente)

print (f'{r1}')
print (f'{r2}')
print (f'{r3}')