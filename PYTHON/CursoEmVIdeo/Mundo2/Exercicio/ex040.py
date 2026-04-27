import os
os.system('cls')

ano = int(input('Ano de nascimento: '))
idade = 2025 - ano

if idade > 18:
    print(f'Passou {idade - 18} ano(s) do prazo')
elif idade < 18:
    print(f'Ainda faltam {18 - idade }, relaxa')
else:
    print('HORA DE SE ALISTAR')