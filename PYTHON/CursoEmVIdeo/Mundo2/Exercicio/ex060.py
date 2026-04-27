import os
os.system('cls')

numeros = []
for i in range(0, 2):
    num = int(input(f'Insira o numero {i}: '))
    numeros.append(num)

opcao = 0
while (opcao != 5):
    print('===== MENU =====')
    print('1. SOMAR')
    print('2. MUTIPLICAR')
    print('3. MAIOR')
    print('4. NOVOS NUMEROS')
    print('5. SAIR')
    opcao = int(input('Insira uma opção: '))
    
    match(opcao):
        case 1:
            print('=== SOMAR ===')
            resultado = 0
            qntd = len(numeros)
            for i in range(0, qntd):
                resultado += numeros[i]
            print(f'Resultado:{resultado}') 
            continuar = int(input('Deseja continuar?(1 = sim/ 2 = não): '))
            if (continuar == 1): os.system('cls')
            if (continuar == 2): os.system('cls'); break
            
        case 2:  
            print('=== MULTIPLICAR ===')
            resultado = 1
            qntd = len(numeros)
            for i in range(0, qntd):
                resultado *= numeros[i]
            print(f'Resultado:{resultado}')
            continuar = int(input('Deseja continuar?(1 = sim/ 2 = não): '))
            if (continuar == 1): os.system('cls')
            if (continuar == 2): os.system('cls'); break
        
        case 3: 
            print('=== MAIOR NUMERO  ===')
            maior = max(numeros)
            print(f'O maior numero é: {maior}')
            continuar = int(input('Deseja continuar?(1 = sim/ 2 = não): '))
            if (continuar == 1): os.system('cls')
            if (continuar == 2): os.system('cls'); break
            
        case 4: 
            print('=== ADICIONAR NUMEROS ===')
            qntdNumeros = int(input('Quantos numeros deseja adicionar?: '))
            for i in range(0, qntdNumeros):
                 num = int(input(f'Insira o numero que voce deseja adicionar: '))
                 numeros.append(num)
            continuar = int(input('Deseja continuar?(1 = sim/ 2 = não): '))
            if (continuar == 1): os.system('cls')
            if (continuar == 2): os.system('cls'); break
        
        
            
            
            
