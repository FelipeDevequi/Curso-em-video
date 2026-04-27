import os
os.system('cls')

Maior = Menor = 0
qntd = 0
n = 0
vf = 0

n = int(input('Digite um valor: '))
while n != 999:
    qntd+=1
    if qntd == 1:
        Maior = Menor = n
        
    if n> Maior:
        Maior = n
    if n< Menor:
        Menor = n
    
    vf+=n
    n = int(input('Digite um valor: '))
    
media = vf / qntd

print(f'\nO maior numero digitado foi: {Maior}')
print(f'O menor numero digitado foi: {Menor}')        
print(f'A media dos numeros diigtados é: {media:.2f}')