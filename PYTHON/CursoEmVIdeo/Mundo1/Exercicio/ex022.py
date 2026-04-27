import os
os.system('cls')

nome = input('Nome Completo: ')
nomearrumado = nome.replace(' ', '')

print(f'Nome Maiúsculo: {nome.upper()}')
print(f'Nome Minúsculo: {nome.lower()}')
print(f'Quantidade de letras(tirando espaços): {len(nomearrumado)}')
print(f'Quantidade de letra no 1o nome: {nome.find(' ')}')