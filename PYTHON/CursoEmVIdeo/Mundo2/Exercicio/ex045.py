import os
os.system('cls')

valorProduto = float(input('Valor do produto: '))
 
print(f"""
{60*'-'}
1. A vista dinheiro/Cheque  (10% desconto)   
2. A vista no cartão        (5% desconto)
3. Em até 2x no cartão      (Preço normal)
4. 3x ou mais no cartão     (20% de juros)  
{60*'-'}      
      """)

escolha = int(input('Insira seu metodo: '))

if escolha == 1:
    print('A vista dinheiro/Cheque')
    print(f'Valor normal: {valorProduto}')
    print(f'Valor com desconto: {valorProduto * 0.90}')
elif escolha == 2: 
    print('A vista no cartão')
    print(f'Valor normal: {valorProduto}')
    print(f'valor com desconto: {valorProduto - (valorProduto * 0.95)}')
elif escolha == 3:
    print('Em até 2x no cartão')       
    print(f'Valor: {valorProduto}')
elif escolha == 4:
    print('3x ou mais no cartão')
    print(f'Valor normal: {valorProduto}')
    print(f'Valor com juros: {valorProduto * 1.20}')
else:
    print('Digite um numero valido')