
import os
import time
os.system('cls')    

lista = []

contador=0

while contador <10:

    numero=int(input(' INFORME O UM NÚMERO -----> '))
    lista.append(numero)
    contador+=1
    for n in lista:
        if n == numero:
            print(f'O NÚMERO {numero} JÁ ESTÁ NA LISTA')
            break
    else:

        print(f' VOCÊ JÁ ADICIONOU {contador} NÚMERO(S) NA LISTA ')
        os.system('cls')

    
    lista.sort()
    print(f' OS NÚMEROS ADICIONADOS FORAM {lista} ')
 