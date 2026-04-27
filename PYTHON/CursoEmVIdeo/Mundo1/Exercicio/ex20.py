from random import shuffle

lista = []

for i in range (3):
    carta = input('carta: ')
    lista.append(carta)

print(lista)
shuffle(lista)
print(lista)