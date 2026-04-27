import os
os.system('cls')

pesos = []
for i in range(0,7):
    peso = float(input('Informe seu peso: '))
    pesos.append(peso)
    
print(f'Menor peso: {min(pesos):.2f}')
print(f'Maior peso: {max(pesos):.2f}')

