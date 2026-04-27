import os

os.system('cls')

tamanho = float(input("Tamanho do arquivo(MB): "))
Mbps = float(input("velocidade MBPS: "))

# Converte a velocidade de Mbps para MBps
MBps = Mbps / 8 #1 bity = 8 bity

temposeg = tamanho / MBps
tempomin = tamanho / temposeg

print (f'aproximadamente {tempomin:.2f}')
