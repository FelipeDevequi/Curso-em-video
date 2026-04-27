import os
os.system("cls")

# Entrada de dados
valor_hora = float(input("Valor da hora: "))
qtd_horas = int(input("Quantidade de horas no mês: "))

# Cálculo do salário bruto
salario_bruto = valor_hora * qtd_horas

# Descontos fixos
inss = salario_bruto * 0.10
sindicato = salario_bruto * 0.03
fgts = salario_bruto * 0.11  # pago pela empresa, não desconta

# IR conforme faixas
if salario_bruto <= 900:
    ir = 0
elif salario_bruto <= 1500:
    ir = salario_bruto * 0.05
elif salario_bruto <= 2500:
    ir = salario_bruto * 0.10
else:
    ir = salario_bruto * 0.20

# Total de descontos e salário líquido
total_descontos = inss + sindicato + ir
salario_liquido = salario_bruto - total_descontos

# Saída formatada
print(f"Salário Bruto: ({valor_hora:.2f} * {qtd_horas})      : R$ {salario_bruto:8.2f}")
if ir == 0:
    print(f"(-) IR (Isento)                 : R$ {'Isento':>8}")
else:
    print(f"(-) IR ({int(ir / salario_bruto * 100)}%)                  : R$ {ir:8.2f}")
print(f"(-) INSS (10%)                  : R$ {inss:8.2f}")
print(f"(-) Sindicato (3%)              : R$ {sindicato:8.2f}")
print(f"FGTS (11%)                      : R$ {fgts:8.2f}")
print(f"Total de descontos              : R$ {total_descontos:8.2f}")
print(f"Salário Líquido                 : R$ {salario_liquido:8.2f}")
