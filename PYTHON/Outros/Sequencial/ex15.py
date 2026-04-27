import os
import math

os.system('cls')

TmnhArea = float(input('area pintada(m²): '))

#1l para 6m²
lata18l = 80
galao3_6 = 25


areaFolga = 1.1 * TmnhArea

print ('Escolha um numero')
print ('#################')
print ('1.comprar apenas latas de 18 litros')
print ('2.comprar apenas galões de 3,6 litros')
print ('3.melhor escolha')
opcao = int(input('inisra: '))

match opcao:
    case 1 :
        os.system('cls')
        qnt = areaFolga / 18
        valor = qnt * 80

        print (f'Quantidade (18l): {qnt}')
        print (f'Valor total(R$): {valor:.2f}')

    case 2:
        os.system('cls')
        qnt = areaFolga / 3.6
        valor = qnt * 25
        
        print (f'Quantidade (3,6L): {qnt}')
        print (f'Valor (R$): {valor:.2f}')
    case 3:
        os.system('cls')
        latas = math.floor(areaFolga / 18)
        arearest = areaFolga - (latas * 18)
        galoes = math.floor (arearest / 3.6)

        #floor arredonda para baixo
        #ceil arredonda para cima

        valor = (galoes * galao3_6) + (latas * lata18l)
  
        print (f'{latas}')
        print (f'{galoes}')
        print (f'{valor}')

        