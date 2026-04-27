import os 
from time import sleep

for i in range(10, 0, -1):
    print(i)
    sleep(0.2)

print('BOOOMM')
sleep(2)
os.system('cls')