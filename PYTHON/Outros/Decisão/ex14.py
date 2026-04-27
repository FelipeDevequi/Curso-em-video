import os
os.system("cls")

conceitos = [
    (9.0, 10.0, "A"), 
    (7.5, 9.0, "B"),
    (6.5, 7.5, "C"),
    (4.0, 6.5, "D"),
    (0.0, 4.0, "E")
]


n1 = float(input("nota 1: "))
n2 = float(input("nota 2: "))
os.system("cls")
media = (n1+n2) / 2

conceito_final = None
for min, max, letra in conceitos:
  if min <= media <= max: 
      conceito_final = letra
      break
  
if conceito_final is None:
    print("Nota inválida")
else:
    print(f"Média: {media}")
    print(f"Conceito: {conceito_final}")
 
if conceito_final in ["D" in "E"]:
 print("REPROVADO")
else:
 print("APROVADO")