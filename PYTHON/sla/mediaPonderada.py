import os
os.system('cls')

while True:
    nomeAluno = input('Nome do aluno(a): ')
    
    soma_pesos = 0
    soma_ponderada = 0

    for i in range(1, 4):
        while True:  # repete até o usuário digitar corretamente
            try:
                nota = float(input(f'Nota {i}: '))
                peso = float(input(f'Peso da nota {i}: '))
                break  # sai do while se deu tudo certo
            except ValueError:
                print('❌ Erro: digite apenas números! Tente novamente.\n')

        soma_ponderada += nota * peso
        soma_pesos += peso
    
    media = soma_ponderada / soma_pesos

    print(f'\nMédia ponderada de {nomeAluno}: {media:.1f}')
    print('Situação:', 'Aprovado ✅' if media >= 7 else 'Reprovado ❌')
    
    continuar = input('\nDeseja continuar? (S/N): ').strip().lower()
    if continuar == 'n':
        os.system('cls')
        print('Programa encerrado.')
        break
    os.system('cls')
