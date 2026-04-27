import os
os.system('cls')

arqGB = float(input("Arquivo em GB: "))
MB = arqGB * 1024
KB = arqGB * 1024 * 1024 

print (f'mb: {MB}')
print (f'kb: {KB}')