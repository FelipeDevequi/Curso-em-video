import os
os.system('cls')

prod1 = float(input("Preço prod1: "))
prod2 = float(input("Preço prod2: "))
prod3 = float(input("Preço prod3: "))

esc = min(prod1, prod2, prod3)
if prod1 == prod2 == prod3:
 print("td igual")
else:
    print(f'{esc}')