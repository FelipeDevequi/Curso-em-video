import os

lista_cidade = []

def limpar_tela():
    os.system("cls")

def inserir_cidades():
    while True:
        try:
            quantidade = int(input("Deseja adicionar quantas cidades? (0 para sair): "))
        except ValueError:
            print("Digite um número inteiro válido.")
            continue

        if quantidade == 0:
            break

        for i in range(quantidade):
            nome_cidade = input("Insira a cidade: ").lower().strip()

            while True:
                try:
                    populacao = int(input("Insira população: "))
                    if populacao <= 0:
                        print("O número deve ser positivo.")
                    else:
                        break
                except ValueError:
                    print("Digite um número inteiro válido.")

            cidade = {
                "Nome": nome_cidade,
                "População": populacao
            }
            lista_cidade.append(cidade)
            print("Adicionado com sucesso!")

        input("Pressione Enter para continuar...")
        limpar_tela()

def menor_cidade():
    if not lista_cidade:
        print("Não existem cidades cadastradas ainda.")
    else:
        menor = min(lista_cidade, key=lambda x: x["População"])
        print(f"CIDADE COM MENOR POPULAÇÃO: {menor['Nome']} -> {menor['População']}")
    input("Pressione Enter para continuar...")
    limpar_tela()

def maior_cidade():
    if not lista_cidade:
        print("Não existem cidades cadastradas ainda.")
    else:
        maior = max(lista_cidade, key=lambda x: x["População"])
        print(f"CIDADE COM MAIOR POPULAÇÃO: {maior['Nome']} -> {maior['População']}")
    input("Pressione Enter para continuar...")
    limpar_tela()

def menu():
    while True:
        print("1. INSERIR CIDADE")
        print("2. MAIOR POPULAÇÃO")
        print("3. MENOR POPULAÇÃO")
        print("4. FINALIZAR")
        try:
            escolha = int(input("Escolha uma opção: "))
        except ValueError:
            limpar_tela()
            print("Digite um número válido.")
            continue

        limpar_tela()
        if escolha == 1:
            inserir_cidades()
        elif escolha == 2:
            maior_cidade()
        elif escolha == 3:
            menor_cidade()
        elif escolha == 4:
            print("Programa finalizado!")
            break
        else:
            print("Digite um número válido.")

menu()
