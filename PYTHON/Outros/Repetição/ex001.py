import os
os.system('cls')

senha = input('digite sua senha: ')

while True:
    senhaVerif = input('Digite a senha novamente: ')
    if senha != senhaVerif:
        print('A senha não estão igauis: ')
    else:
        print('As senhas conferem')
        break