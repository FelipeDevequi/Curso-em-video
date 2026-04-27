import math
cateto1 = float(input('cateto 1: '))
cateto2 = float(input('cateto 2: '))

result = math.hypot(cateto1, cateto2)
print(f'cateto 1: {cateto1}')
print(f'cateto 2: {cateto2}')
print(f'hipotenusa: {result}')