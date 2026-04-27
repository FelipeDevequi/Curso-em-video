import os
os.system("cls")


lista_motorista = []
lista_passageiro = []
lista_corridas = []


def cadastro_motorista():
    while True:
         nome_Uber = input("Insira seu nome: ")
         carro = input("Insira seu carro: ")
         placa = input("Placa: ")
         if len(placa) == 7:
            break
         else:
            print("a plca deve conter 7 caracters")
        
    motorista = {
        "NOME MOTORISTA": nome_Uber,
        "CARRO: ": carro,
        "PLACA: ": placa
    }
    
    lista_motorista.append(motorista)
    print("Cadastrado com sucesso")
    
        
def cadastro_passageiro():
    nome_Passageiro = input("Insira seu nome: ")
    telefone = int(input("Seu telefone: "))
    
    passageiro = {
    "NOME: ": nome_Passageiro,
    "TELEFONE: ": telefone,
    }
    
    lista_passageiro.append(passageiro)
    print("Cadastrado com sucesso")
    os.system("cls")
    
def solicitar_corrida ():
     os.system("cls")
     numero_endereco = input("Insira o numero do endereço: ")
     rua = input("Insira a rua: ")
     bairro = input("Insira o bairro: ")
     selecionar_motorista = input("Nome do motorista").lower()
    
     while True:
        selecionar_motorista = input("Nome do motorista").lower()
        motorista_encontrado = None
        for motorista in lista_motorista:
            if motorista["NOME MOTORISTA"].lower() == selecionar_motorista:
                motorista_encontrado = selecionar_motorista
                break
            
            if motorista_encontrado:
                break
            else:
                print("Motorista nao encontrado")
        
    
        corrida = {
        "motorista": motorista_encontrado,
        "endereco": {
        "numero": numero_endereco,
        "rua": rua,
        "bairro": bairro
        }
    }

def escolher ():
    os.system("cls")

    escolha = input(str("escolha um motorista para a corrida: "))
    while True:
       for motorista in lista_motorista:
         if motorista['NOME MOTORISTA'].lower() == escolha.lower():
            print("motorista definido")
            break
         else: 
             ("nome não cadastrado")            
 
lista_corridas.append(escolher)