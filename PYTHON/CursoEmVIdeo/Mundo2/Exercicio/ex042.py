import os 
import datetime
os.system('cls')

anoNascimento = int(input('Informe o ano de nacimento: '))

dataatual = datetime.date.today()
idade = (dataatual.year) - anoNascimento

print(idade)
if idade <= 9: print('mirim') 
elif idade <= 14: print('Infatil')
elif idade <= 19: print('Junior')
elif idade == 20: print('Sênior')
else: print('Master')