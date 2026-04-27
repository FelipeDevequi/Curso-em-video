import os
os.system('cls')

letra = input('Insira uma palavra: ').lower().strip()
quantidade = letra.count('a')

print(f"""
      quantidade de "A": {quantidade}
      posição do 1o "A": {letra.find('a')}
      posição do ultimo "A": {letra.rfind('a')}

    """)