import os
os.system('cls')

pesoPeixe = float(input("Peso do peixe: "))

if pesoPeixe <= 50:
        print('Não será multado')
else:
        multa = (pesoPeixe - 50) * 4
        print(f'Multa de: {multa}')
    