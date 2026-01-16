from random import randint
from time import sleep
numeros = []


def sorteio():
        for v in range(0,5):
            numeros.append(randint(0,10))
        print('Sorteando 5 valores da lista: ', end='')
        for v in numeros:
            print(f'{v}', end=' ')
            sleep(0.5)
        print('PRONTO!')


def par():
        somapar = 0
        for v in numeros:
            if v % 2 == 0:
                somapar += v
        print(f'Somando os valores pares de {numeros}, temos {somapar}')


sorteio()
par()