
import os
os.system("cls")

a = int(input("Lado1: "))
b = int(input("Lado2: "))
c = int(input("Lado3: "))

if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        tipo = "Equilátero"
    elif a == b or a == c or b == c:
        tipo = "Isósceles"
    else:
        tipo = "Escaleno"
    print(f"Os lados formam um triângulo {tipo}.")
else:
    print("Os lados não formam um triângulo.")