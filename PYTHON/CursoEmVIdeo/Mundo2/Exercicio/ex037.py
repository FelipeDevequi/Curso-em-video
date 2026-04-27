import os
from colorama import Fore, init

os.system('cls')
init()

valorCasa = float(input('Valor da casa: '))
salario = float(input('Informa seu salario: '))
anos = int(input('Em quantos anos você vai pagar: '))

prestacaoMensal = valorCasa / (anos * 12)

if prestacaoMensal > salario * 0.30:
    print(Fore.RED + 'Emprestimo negado')
else:
    print(Fore.GREEN + 'Emprestimo concedido') 