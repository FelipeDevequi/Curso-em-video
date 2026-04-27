import os
os.system('cls')

primeiro = int(input('Digite o 1 numero: '))
segundo = int(input('Digite o 2 numero: '))

if primeiro > segundo:
    print('O primeiro é maior')
elif segundo > primeiro:
    print('O segundo é maior')
else:
    print('Ambos são iguais')