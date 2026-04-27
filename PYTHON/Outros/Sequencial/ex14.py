import os
os.system('cls')

hValor = float(input("Qnt você recebe: "))
nHoras = float(input("Qnts horas você trabalha: "))

salarioBruto = hValor * nHoras

Sindicato = salarioBruto * 0.05
INSS = salarioBruto * 0.08
IR = salarioBruto * 0.11

descontos = salarioBruto * (0.11 + 0.08 + 0.05) #todos descontos
salarioLiquido = salarioBruto - descontos

print (f'SB: {salarioBruto:.2f}')
print (f'Sindicato(5%): {Sindicato:.2f}')
print (f'INSS(8%): {INSS:.2f}')
print (f'IR(11%): {IR:.2f}')
print (f'sL: {salarioLiquido:.2f}')