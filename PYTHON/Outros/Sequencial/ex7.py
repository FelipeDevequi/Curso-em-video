import os
os.system('cls')

hValor = float(input("valor por hora: "))
hQnt = float(input("Horas trabalhadas: "))

salario = hValor * hQnt 

print (f'Salário total: {salario}')