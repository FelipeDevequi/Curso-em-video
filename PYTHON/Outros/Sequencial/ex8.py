import os
os.system('cls')

TempF = float(input('insira a temperatura F: '))
C = 5 * ((TempF-32) / 9)

print(f'temp em C: {C}')