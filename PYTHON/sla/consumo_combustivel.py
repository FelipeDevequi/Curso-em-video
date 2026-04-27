import os
os.system('cls')

print('====== CONTROLE DE CONSUMO ======')

viagens = 0
consumos = []  # lista pra armazenar o consumo de cada viagem

while True:
    while True:
        try:
            qntd_KM = float(input('Insira a quantidade de KM rodados: '))
            qntd_Combustivel_gasto = float(input('Quantidade de combustível gasto (em litros): '))
            
            if qntd_KM <= 0 or qntd_Combustivel_gasto <= 0:
                print('❌ Valores devem ser maiores que zero.\n')
                continue
            
            consumo = qntd_KM / qntd_Combustivel_gasto
            consumos.append(consumo)
            viagens += 1

            print(f'\nConsumo médio desta viagem: {consumo:.2f} km/l\n')
            break

        except ValueError:
            print('❌ Erro: insira apenas números válidos.\n')
    
    escolha = input('Deseja registrar outra viagem? (S/N): ').strip().lower()
    if escolha == 'n':
        break
    os.system('cls')

# ======= RESUMO FINAL =======
os.system('cls')
print('====== 🧾 RESUMO FINAL ======')
if viagens > 0:
    media_geral = sum(consumos) / len(consumos)
    print(f'Total de viagens registradas: {viagens}')
    print(f'Média geral de consumo: {media_geral:.2f} km/l')
    print(f'Mais econômica: {max(consumos):.2f} km/l')
    print(f'Menos econômica: {min(consumos):.2f} km/l')
else:
    print('Nenhuma viagem registrada.')
print('=============================')
