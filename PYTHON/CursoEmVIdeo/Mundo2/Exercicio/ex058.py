from os import system
system('cls')

genero = str(input('Digite seu genero: ')).upper()
while (genero != 'F' and genero != 'M'):
    genero = str(input('Digite corretamente seu genero: ')).upper()
    
print('fim')