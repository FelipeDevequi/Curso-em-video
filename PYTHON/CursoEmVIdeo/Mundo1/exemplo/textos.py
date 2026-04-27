import os
os.system('cls')

frase = 'Curso em Video Python'
print(frase)
print("")
print(10*'_', 'Testes', 10*'_')
print(frase[3])
print(frase[7:13])
print(frase[:13])
print(frase[4:])
print(frase[6:19:3])
print(frase[3::2])
print(frase[::2])

print("")
print(10*'_', 'Aspas triplas', 10*'_')
print("""Nulla proident dolor consequat sit non exercitation officia amet ipsum.
Velit consectetur qui irure nostrud tempor 
voluptate nostrud sint cupidatat deserunt;
Amet magna nisi mollit voluptate commodo. Esse reprehenderit consequat
culpa culpa dolore eu.""")

print("")
print(10*'_', 'Objetos', 10*'_')
print(frase.count('o'))
print(len(frase))

print("")
print(10*'_', 'Replace', 10*'_')
frasetrocada = frase.replace('Python', 'Android')
print(frasetrocada)

print("")
print(10*'_', 'Find', 10*'_')
print(frase.lower().find('video'))

print("")
print(10*'_', 'Splint', 10*'_')
dividido = frase.split()
print(dividido)
print(dividido[0])
print(dividido [3] [4])