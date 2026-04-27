import os
os.system('cls')

nome_completo = input('digite seu nome: ').title().split()

print(nome_completo)
print (f"""
       Primeiro nome: {nome_completo [0]}
       Segundo nome: {nome_completo [-1]}
       """)