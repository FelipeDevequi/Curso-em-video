import os
os.system('cls')


mediaIdade = 0
qntdMulher = 0


maioridadeHomem = 0
nomevelho = ''

for i in range (1, 4):
    print(f'========== {i} PESSOA ==========')
    nome = str(input('Nome: '))
    genero = str(input('Genero(M/F): '))
    idade = int(input('Idade: '))
    
    if (i == 1 and genero in'Mm'):
        maioridadeHomem = idade
        nomevelho = nome
    if genero in "Mm" and idade > maioridadeHomem:
        maioridadeHomem = idade
        nomevelho = nome
    
    mediaIdade += idade
    
    if (genero  in "Ff" and idade < 20):
        qntdMulher += 1
        


print('')
print(f'A média de idade do grupo é: {mediaIdade/4}')
print(f'A quantidade de mulheres abaixo de 20 anos é: {qntdMulher}')
print(f'O homem mais velho é {nomevelho}, ele tem {maioridadeHomem}')