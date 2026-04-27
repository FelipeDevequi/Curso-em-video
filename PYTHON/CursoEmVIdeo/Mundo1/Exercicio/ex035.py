import os
os.system('cls')

Salario = float(input('Insira seu salario: '))

if Salario > 1250:
    SalarioFinal = (Salario * 0.10) + Salario
    print(f'Salario atual: {Salario}')
    print(f'Salario com 10% de aumento: {SalarioFinal}')
else:
    SalarioFinal = (Salario * 0.15) + Salario
    print(f'Salario atual: {Salario}')
    print(f'Salario com 15% de aumento: {SalarioFinal}')