import os
os.system('cls')

n1 = float(input("Nota 1: "))
n2 = float(input("nota 2: "))

media = (n1+n2) / 2

if media >= 7:
    print ("Aprovado")
elif media == 10:
    print("aprovado com distinção")
else:
    print("Reprovado")