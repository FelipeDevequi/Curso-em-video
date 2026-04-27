import os
os.system('cls')

while True:
    n = float(input('Digite um numero de 0 a 10: '))
    if n >= 0 and n <= 10:
        print('Nummero valido')
        break
    else:
        print('numero invalido(digite entre 0 e 10)')