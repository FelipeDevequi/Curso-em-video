# Lista que vai armazenar todos os alunos
lista_alunos = []

# Função para coletar notas de um aluno
def coletar_notas():
    notas = []
    quantidade = int(input("Quantas notas o aluno terá? "))
    for i in range(quantidade):
        while True:
            try:
                nota = float(input(f"Digite a nota {i+1}: "))
                if 0 <= nota <= 10:
                    notas.append(nota)
                    break
                else:
                    print("Digite uma nota entre 0 e 10.")
            except ValueError:
                print("Valor inválido. Digite um número.")
    return notas

# Função para adicionar um aluno
def adicionar_aluno():
    nome = input("Nome do aluno: ")
    if nome.lower() == "sair":
        return False  # sinaliza para parar
    notas = coletar_notas()
    aluno = {"nome": nome, "notas": notas}
    lista_alunos.append(aluno)
    print(f"Aluno {nome} adicionado com sucesso!")
    return True

# Função para calcular a média das notas
def calcular_media(notas):
    return sum(notas) / len(notas)

# Função para verificar situação do aluno
def situacao_aluno(media):
    if media >= 7:
        return "Aprovado"
    elif media >= 5:
        return "Recuperação"
    else:
        return "Reprovado"

# Função para buscar aluno pelo nome
def buscar_aluno(nome):
    for aluno in lista_alunos:
        if aluno["nome"].lower() == nome.lower():
            media = calcular_media(aluno["notas"])
            situacao = situacao_aluno(media)
            print(f"Nome: {aluno['nome']}")
            print(f"Notas: {aluno['notas']}")
            print(f"Média: {media:.2f}")
            print(f"Situação: {situacao}")
            return
    print("Aluno não encontrado.")

# Loop principal para adicionar alunos
while True:
    if not adicionar_aluno():
        break

# Exemplo de busca de aluno
nome_busca = input("Digite o nome do aluno que deseja buscar: ")
buscar_aluno(nome_busca)
