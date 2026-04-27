import os
os.system('cls')

n1 = int(input('Digite o n1: '))
n2 = int(input('Digite o n2: '))
n3 = int(input('Digite o n3: '))

lista = [n1,n2,n3]
sorted(lista)
print(lista)

menor = lista[0] + lista[1]

if menor > lista [2]:
    print('da pra fazer um triangulo')
else:
    print('Não da pra fazer um triangulo')


