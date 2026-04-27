import os
os.system('cls')

n1 = float(input("Numero: "))
n2 = float(input("Numero: "))

if n1 == n2:
    print ('são iguais')
else:
    maior = max(n1, n2)
    print (f'{maior}')