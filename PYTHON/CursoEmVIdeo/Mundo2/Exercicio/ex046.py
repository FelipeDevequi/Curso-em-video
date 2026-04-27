import os
import random
os.system('cls' if os.name == 'nt' else 'clear')

def jogos(usuario, computador):
    if usuario == computador:
        print("Empate!")
    elif usuario == "pedra" and computador == "tesoura":
        print("Pedra ganha! Você venceu!" if usuario == "pedra" else "Pedra ganha! PC venceu!")
    elif usuario == "tesoura" and computador == "papel":
        print("Tesoura ganha! Você venceu!" if usuario == "tesoura" else "Tesoura ganha! PC venceu!")
    elif usuario == "papel" and computador == "pedra":
        print("Papel ganha! Você venceu!" if usuario == "papel" else "Papel ganha! PC venceu!")
    else:
        print("Você perdeu! 😅")

opcoes = ["pedra", "papel", "tesoura"]
PCescolha = random.choice(opcoes)
USERescolha = input("Escolha Pedra, Papel ou Tesoura: ").lower().strip()

print(f"\nVocê escolheu: {USERescolha}")
print(f"O PC escolheu: {PCescolha}\n")

jogos(USERescolha, PCescolha)
