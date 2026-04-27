import os
import random
os.system('cls')

velUser = random.randint(70, 90)

if velUser > 80:
    multa = 7 * (velUser - 80)
    print(f"""
          velocidade: {velUser}
          Você foi multado
          valor da multa: {multa}
          """)
else:
    print(f'Velocidade {velUser}')
    print('Você não foi multado')