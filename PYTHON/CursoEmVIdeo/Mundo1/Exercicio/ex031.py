import os
os.system('cls')

KM_Viagem = int(input('Insira a distacia da viagem: '))

if KM_Viagem <= 200:
    valorFinal = KM_Viagem * 0.50
    print(f'Distancia: {KM_Viagem}')
    print(f'Valor Final: {valorFinal}')
else:
    valorFinal = KM_Viagem * 0.45
    print(f'Distancia: {KM_Viagem}')
    print(f'Valor Final: {valorFinal}')