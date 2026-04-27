import math

n = float(input('Digite um numero: '))

nRadiano = math.radians(n)

sin = math.sin(nRadiano)
cos = math.cos(nRadiano)
tan = math.tan(nRadiano)

print(f'SIN: {sin:.2f}')
print(f'COS: {cos:.2f}')
print(f'TAN: {tan:.2f}')
