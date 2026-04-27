import os
os.system('cls')

altura = float(input('Insira sua altura: '))
peso = float(input('Insira seu peso: '))

IMC = peso / (altura ** 2)

if IMC < 18.5:
    print('Abaixo do peso')
    print(f'{IMC:.2f}')
elif 18.5 <= IMC < 25:
    print('Peso ideal')
elif 25 <= IMC < 30:
    print('Sobrepeso')
elif 30 <= IMC < 40:
    print('Obesidade')
else:
    print('Obesidade Mórbida')