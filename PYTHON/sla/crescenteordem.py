import os 
os.system('cls')

while True:
    cntg = 0
    nInicial = int(input('Digite o numero inicial: '))
    nFinal = int(input('Digite o numeor final: '))
    if nFinal < nInicial:
        print('O numero final não pode ser menor que o inicial')
        nFinal = int(input('Digite o numero final: '))
        
    for  i in range(nInicial, nFinal +1):
        print(i)
        cntg += 1
        
    print(f'total de numero exibidos:{cntg}')
    break