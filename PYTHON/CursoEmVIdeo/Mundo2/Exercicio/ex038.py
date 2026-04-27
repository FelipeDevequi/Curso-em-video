import os
os.system('cls')

while True:
    
 print(f"""
 {60*'='}
 ESCOLHA UMA BASE DE CONVERSÃO
 1. Binario
 2. Octal
 3. Hexadecimal 
 4. Sair
 {60*'='}
 """)
 
 
 escolha = int(input('Insira um numero: '))
 if escolha == 4: break
 
 numeroEscolhido = int(input('Insira um numero: '))
 os.system('cls')

 match escolha:
    case 1:
        print(f'Numero: {numeroEscolhido}')
        print(f'Numero em Binario: {bin(numeroEscolhido)}')
        
    case 2:
        print(f'Numero Escolhido: {numeroEscolhido}')
        print(f'Numero em Octal: {oct(numeroEscolhido)}')
        
    case 3: 
        print(f'Numero Escolhido: {numeroEscolhido}')
        print(f'Numero em Hexadecimal: {hex(numeroEscolhido)}')
 
    