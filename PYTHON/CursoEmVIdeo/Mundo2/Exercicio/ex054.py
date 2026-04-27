import os
os.system('cls')

frase = str(input("Digite uma palavra: ")).upper().strip()

palavra = frase.split()
junto = ''.join(palavra)
qnt = len(junto)

inverso = ''

for i in range(qnt-1, -1, -1):
    inverso += junto[i]
    
if (inverso == junto):
    print('PALINDROMO')
else:
    print('NÃO PALINDROMO')