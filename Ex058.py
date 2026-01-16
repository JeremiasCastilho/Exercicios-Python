from random import randint
computador = randint(0,10)
jogador = 1
jogadas = 0
print('Olá sou o computador, e pensei em um número de 0 a 10.. Tente adivinhar.')
while computador != jogador:
    jogador = int(input('Qual a sua jogada?:'))
    jogadas += 1
    if jogador > computador:
        print('Menos... Tente mais uma vez.')
    elif jogador < computador:
        print('Mais... Tente mais um vez.')
print('Você precisou de {} jogadas para vencer, parabéns! ' .format(jogadas))
