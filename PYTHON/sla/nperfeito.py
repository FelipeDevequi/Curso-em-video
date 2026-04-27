import os
os.system('cls')

print('=== Verificador de Número Perfeito ===')

n = int(input('Informe um número inteiro positivo: '))

if n <= 0:
    print('Por favor, digite um número positivo.')
else:
    soma_divisores = 0

    for i in range(1, n):
        if n % i == 0:
            soma_divisores += i

    print(f'\nSoma dos divisores de {n} (excluindo ele mesmo): {soma_divisores}')

    if soma_divisores == n:
        print(f'{n} é um número perfeito!')
    else:
        print(f'{n} não é um número perfeito.')
