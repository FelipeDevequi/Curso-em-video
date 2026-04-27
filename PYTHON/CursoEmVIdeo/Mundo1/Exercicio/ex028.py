import os
import random
os.system('cls')

nEscolhido = random.randint(1, 5)
nUser = int(input('Adivinhe o numero: '))
if nUser == nEscolhido:
    print('Você ganhou')
else:
    print('Você perdeu')
    
print('Fim de jogo')