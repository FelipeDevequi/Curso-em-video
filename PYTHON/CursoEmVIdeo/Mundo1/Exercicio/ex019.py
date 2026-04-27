import random

lista_nomes = []
for i in range(5):
 nomes = input('Insira os nomes: ')
 lista_nomes.append(nomes)
 
print(f'cara escolhido foi: {random.choice(lista_nomes)}')
print(lista_nomes)