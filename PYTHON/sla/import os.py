import os
os.system("cls")

def verificar_par(numero):        ##PAR OU IMPAR
 if numero % 2 == 0:
    return "Par"
 else:
    return "Impar"

def maior_lista(bnn):        #MAIOR
  maior = max(bnn)
  return maior

def menor_lista(bnn):       ##MENOR
  menor = min(bnn)
  return menor

def media_lista(bnn): ##MEDIA
    soma = 0
    for valor in numeros:
        soma += valor
    media = soma / len(numeros)
    return media

quantidade = int(input("Quantos numeros quer digitar: "))

numeros = []
for i in range(quantidade):
    valor = int(input("Digite um número: "))
    numeros.append(valor)

os.system("cls")

print("Lista digitada", numeros)

print("Maior número: ", maior_lista(numeros))
print("Menor número: ", menor_lista(numeros))
print("Média: ", media_lista(numeros))

for valor in numeros:
    print(f"O número {valor} é {verificar_par(valor)}")
