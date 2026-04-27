import os
os.system('cls')

a = int(input('Insira o 1 lado: '))
b = int(input('Insira o 2 lado: '))
c = int(input('Insira o 3 lado: '))

if a < c + b and c < b + a and b < a + c:
    if a == b == c:
        print('Equilatero')
    elif a != b and b != c and c != a:
        print('Escaleno')
    else:
        print('Isóceles')
else:
    print('Triangulo invalido')