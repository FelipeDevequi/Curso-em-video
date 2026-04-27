import os
os.system('cls')

Ptermo = int(input('Informe o 1 termo:'))
razao = int(input('Informe a razão: '))
i = 1


print(f'\nPrimero termo: {Ptermo}')
print(f'Razão: {razao}')
print('=== 10 PRIMEIROS TERMOS ===')
print(f'{Ptermo}', end='')
while(i != 10):    
    Ptermo += razao
    print(f',{Ptermo}', end='')
    i += 1