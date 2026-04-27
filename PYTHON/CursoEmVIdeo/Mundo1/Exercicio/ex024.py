import os
os.system('cls')

nome_cidade = input('Insira o nome de usa cidade: ').lower()
nome_cidade_spl = nome_cidade.split()
if nome_cidade_spl[0] == 'santo':
    print('Sua cidade começa com "Santo"')
else:
    print('Sua cidade não começa com "Santo"')

    