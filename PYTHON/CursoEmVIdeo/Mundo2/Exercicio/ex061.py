import os
os.system('cls')

n = int(input('Insira um numero para calcular o fatorial: '))
resultado = 1

print(f'{n}! = ', end='')
while (n != 0):
        resultado *= n
        print(f'{n}', end='')
        print(f' x ' if n > 1 else f' = {resultado}', end='')
        n -= 1


    