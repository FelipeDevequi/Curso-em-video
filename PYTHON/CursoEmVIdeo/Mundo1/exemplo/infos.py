import os
os.system('cls')

palavra = input('digite uma palavra: ')

print(type(palavra))
print('só tem espaços?: ', palavra.isspace())
print('São apenas numeros?: ', palavra.isnumeric())
print('È apenas alfabetico?:  ', palavra.isalpha())
print('é alfanumerico: ', palavra.isalpha())
print('é apenas maiusculas?: ', palavra.isupper())
print('apenas minusculas?: ', palavra.islower())
