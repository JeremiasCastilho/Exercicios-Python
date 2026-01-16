from random import randint
computador = randint(0,5)
escolha = int(input('Escolha um número de 0 a 5:'))
if escolha == computador:
    print('Parabéns você Ganhou!')
else:
    print('Lamento você perdeu! Eu pensei no Número: {}' .format(computador))


