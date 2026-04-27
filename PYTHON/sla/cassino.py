import random
import os
import time

def limpar_tela():
    os.system("cls")  # Windows
    # os.system("clear")  # Linux/Mac

def cassino_emoji():
    simbolos = ["🍒", "🍋", "🍊", "🍇", "⭐", "💎"]  # emojis da roleta

    while True:
        limpar_tela()
        print("=== CASSINO EMOJI ===")
        input("Pressione Enter para girar a roleta...")

        # roleta girando (animação simples)
        for _ in range(10):
            linha = [random.choice(simbolos) for _ in range(3)]
            print(" | ".join(linha), end="\r")  # \r sobrescreve a linha
            time.sleep(0.2)

        # resultado final
        resultado = [random.choice(simbolos) for _ in range(3)]
        print(" | ".join(resultado))

        # verifica se ganhou
        if resultado[0] == resultado[1] == resultado[2]:
            print("🎉 PARABÉNS! Você acertou os 3! 🎉")
        else:
            print("😢 Não foi dessa vez. Tente de novo!")

        resp = input("Deseja jogar novamente? (s/n): ").lower()
        if resp != "s":
            print("Saindo do cassino... até a próxima!")
            break

cassino_emoji()
