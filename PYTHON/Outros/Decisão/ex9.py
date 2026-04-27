import os
os.system('cls')

n1 = int(input("n1: "))
n2 = int(input("n2: "))
n3 = int(input("n3: "))

n = [n1, n2, n3]
n.sort(reverse = True)
print (f"{n}")