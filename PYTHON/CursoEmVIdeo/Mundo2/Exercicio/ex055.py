import os 
os.system('cls')

qnt = 0
for i in range(0, 7,):
    anoNascimento = int(input('Insira seu ano de nascimento: '))
    if 2025 - anoNascimento >= 18:
        qnt += 1
        
print(f'{qnt} pessoas atingiram a maioridade')
        
    