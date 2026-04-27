import os
os.system('cls')
print('===== GERADOR PA ===== ')
print('')
Ptermo = int(input('Insira o 1o termo: '))
razao = int(input('Insira a razão: '))
i = 1



while (i !=0 ):
        print(f'{Ptermo},' if i < 10 else f'{Ptermo}.', end='')
        Ptermo += razao
        i+=1    
        
        if i == 11:
                cont = str(input('\nDeseja continuar: '))
                if cont in 'Nn':
                        i = 0
                if cont in 'Ss':
                        qntd = int(input('Quantos?: '))
                        for a in range (1, qntd):
                                print(f'{Ptermo},' if a < qntd else f'{Ptermo}.', end='')
                                Ptermo += razao
                        i = 10