import os
os.system('cls')


print ("###### TURNOS #######")
print ("M = Matutino")
print ("V = Vespetino")
print ("N = Noturno")
turno = str(input("escolha um turno: ")).lower()


match turno:
    case "m":
        print("Bom Dia!")
    case "v":
        print("Boa Tarde!")
    case "n":
        print("Boa Noite!")