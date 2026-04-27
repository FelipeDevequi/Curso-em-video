import os
os.system('cls')

gen = str((input("digite seu genero F/M: ")))
gen = gen.upper() #para aceita f ou m minusculo tbm


if "F":
    print("Feminino")
elif "M":
    print("masculino")
else:
    print("sexo invalido")