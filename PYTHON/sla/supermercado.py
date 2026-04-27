import os
os.system('cls')

print('======= SISTEMA SUPERMERCADO =======')

total_gasto = 0
produtos_acima_100 = 0
produto_mais_barato = ''
preco_mais_barato = 0
qntd = 0

while True:
    try:
        nome_produto = input('Nome do produto: ').strip().title()
        valor_produto = float(input('Valor do produto (R$): '))
        qntd += 1
        total_gasto += valor_produto

        if valor_produto > 100:
            produtos_acima_100 += 1

        if qntd == 1 or valor_produto < preco_mais_barato:
            preco_mais_barato = valor_produto
            produto_mais_barato = nome_produto

    except ValueError:
        print('❌ Valor inválido. Digite um número.\n')
        continue

    escolha = input('Deseja adicionar mais itens? (S/N): ').strip().lower()
    if escolha == 'n':
        break

os.system('cls')
print('===== 🧾 RESUMO DA COMPRA =====')
print(f'Total gasto: R${total_gasto:.2f}')
print(f'Produtos acima de R$100: {produtos_acima_100}')
print(f'Produto mais barato: {produto_mais_barato} (R${preco_mais_barato:.2f})')
print('===============================')
