import os
import math
os.system('cls')

KMpercorrido = float(input('Quantos KM foi percorrido: '))
DiasAlugados = int(input('Por quantos dias ele foi alugado: '))

pago = (KMpercorrido * 0.15) + (DiasAlugados * 60)

print(f'O valor final pago foi de {pago}')