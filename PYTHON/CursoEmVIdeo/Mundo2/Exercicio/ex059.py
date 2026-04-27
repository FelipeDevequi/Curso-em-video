import os 
import random
os.system('cls')

numeroPC = random.randint(1, 10)

numeroUSER = int(input('Insira um numero: '))
palpite = 0
while (numeroUSER != numeroPC):
    palpite +=1
    if numeroUSER > numeroPC:
        print('O Numero que o computador pensou é menor')
        print('')
        numeroUSER = int(input('Insira outro numero: '))
    else:
        print('O numero que o computador digitou é maior')
        print('')
        numeroUSER = int(input('Insira outro numero: '))

print('Voce venceu')
print(f'Total de palpites: {palpite}')