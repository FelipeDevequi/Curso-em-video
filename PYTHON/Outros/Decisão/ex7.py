import os
os.system('cls')

n1 = int(input("n1: "))
n2 = int(input("n2: "))
n3 = int(input("n3: "))

if n1 == n2 == n3:
    print ("tds numero igauis")
else:
   numerox = max(n1, n2, n3)
   numeron = min(n1, n2, n3)
   print(f'Maior: {numerox}')
   print(f'Menor: {numeron}')