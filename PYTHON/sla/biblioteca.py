import os
os.system("cls")

# Lista que vai armazenar todos os livros
lista_livros = []

# Função para adicionar um livro
def adicionar_livro():
    titulo = input("Título do livro: ")
    autor = input("Autor: ")
    
    while True:
        try:
            ano = int(input("Ano de publicação: "))
            break
        except ValueError:
            print("Digite um ano válido.")
    
    while True:
        try:
            copias = int(input("Quantidade de cópias: "))
            if copias >= 0:
                break
            else:
                print("A quantidade não pode ser negativa.")
        except ValueError:
            print("Digite um número válido.")
    
    livro = {
        "titulo": titulo,
        "autor": autor,
        "ano": ano,
        "copias": copias
    }
    lista_livros.append(livro)
    print(f"Livro '{titulo}' adicionado com sucesso!\n")

# Função para listar todos os livros
def listar_livros():
    if not lista_livros:
        print("Nenhum livro cadastrado.\n")
        return
    for livro in lista_livros:
        print(f"Título: {livro['titulo']}")
        print(f"Autor: {livro['autor']}")
        print(f"Ano: {livro['ano']}")
        print(f"Cópias: {livro['copias']}")
        print("#" * 60)
    print()

# Função para buscar livro pelo título
def buscar_livro():
    titulo_busca = input("Digite o título do livro que deseja buscar: ")
    for livro in lista_livros:
        if livro["titulo"].lower() == titulo_busca.lower():
            print(f"\nLivro encontrado:")
            print(f"Título: {livro['titulo']}")
            print(f"Autor: {livro['autor']}")
            print(f"Ano: {livro['ano']}")
            print(f"Cópias: {livro['copias']}")
            print()
            return
    print("Livro não encontrado.\n")

# Função para atualizar a quantidade de cópias
def atualizar_copias():
    titulo_busca = input("Digite o título do livro que deseja atualizar: ")
    for livro in lista_livros:
        if livro["titulo"].lower() == titulo_busca.lower():
            while True:
                try:
                    novas_copias = int(input(f"Digite a nova quantidade de cópias para '{livro['titulo']}': "))
                    if novas_copias >= 0:
                        livro["copias"] = novas_copias
                        print(f"Quantidade de cópias atualizada para {novas_copias}.\n")
                        return
                    else:
                        print("A quantidade não pode ser negativa.")
                except ValueError:
                    print("Digite um número válido.")
            return
    print("Livro não encontrado.\n")

# Menu principal
def menu():
    while True:
        print("=== Sistema de Biblioteca ===")
        print("1 - Adicionar livro")
        print("2 - Listar livros")
        print("3 - Buscar livro")
        print("4 - Atualizar cópias")
        print("5 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_livro()
        elif opcao == "2":
            listar_livros()
        elif opcao == "3":
            buscar_livro()
        elif opcao == "4":
            atualizar_copias()
        elif opcao == "5":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.\n")

# Executa o menu
menu()
