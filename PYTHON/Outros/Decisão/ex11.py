import os
os.system("cls")

salariofinal = 0
salarionormal = float(input("Salário: "))

if salarionormal <= 280:
    aumento = (20/100) * salarionormal
    
    print(f"Salario antigo: {salarionormal:.2f}")
    print("Aumento: 20%")
    print(f'Aumento: {aumento:.2f}')
    print (f"salario final: {salarionormal + aumento:.2f}") 

elif salarionormal > 280 and salarionormal <= 700:
    aumento = (15/100) * salarionormal
    
    print(f'Salario antigo: {salarionormal:.2f}')
    print("Aumento de 15%")
    print(f"Aumento: {aumento:.2f}")
    print(f"Salario final: {salarionormal + aumento:.2f}")
    
elif salarionormal > 700 and salarionormal <= 1500:
    aumento = (10/100) * salarionormal
    
    print(f'Salario antigo: {salarionormal:.2f}')
    print("Aumento de 10%")
    print(f"Aumento: {aumento:.2f}")
    print(f"Salario final: {salarionormal + aumento:.2f}")
    
elif salarionormal > 1500:
    aumento = (5/100) * salarionormal
    
    print(f'Salario antigo: {salarionormal:.2f}')
    print("Aumento de 5%")
    print(f"Aumento: {aumento:.2f}")
    print(f"Salario final: {salarionormal + aumento:.2f}")

else:
    print("Error")