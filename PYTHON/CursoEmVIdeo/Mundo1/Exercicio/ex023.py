import os
os.system('cls')


while True:
      numero = input('Digite um numero de 0 a 9990: ')
      if len(numero) == 4:
        print(f"""
        unidade: {numero[3]}
        dezenas: {numero[2]}
        centena: {numero[1]}
        milhar : {numero[0]}
        """)
        break
      else:
            print('digite 4 caractres')