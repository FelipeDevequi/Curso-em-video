import os
os.system('cls')

letra = input("digite uma letra: ").lower()#lower trasfroma letra em minuscula

if len(letra) == 1 and letra.isalpha(): #len == 1 faz digita so 1 caracter / isalpha faz com q seja algo de A-Z
 if letra in "aeiou":
    print ("vogal")
 else:
    print ('consoante')
else:
    print("Não pode")