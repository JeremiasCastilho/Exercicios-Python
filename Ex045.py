from random import randint
itens = ('Pedra','Papel','Tesoura')
computador = randint(0, 2)
print('''Suas opções: 
[0] Pedra
[1] Papel
[2] tesoura ''')
jogador = int(input('Qual a sua jogada?'))
print('-=' * 10)
print('Computador jogou {}.'.format(itens[computador]))
print('Jogador jogou {}.' .format(itens[jogador]))
print('-=' * 10)
if computador == 0:
    if jogador == 0:
        print('EMPATE')
    elif jogador == 1:
        print('Jogador ganhou.')
    elif jogador == 2:
        print('Computador ganhou')
    else:
        print('JOGADA INVÁLIDA!')
elif computador == 1:
    if jogador == 0:
        print('Computador ganhou')
    elif jogador == 1:
        print('Empate')
    elif jogador == 2:
        print('Jogador ganhou')
    else:
        print('JOGADA INVÁLIDA!')
elif computador == 2:
    if jogador == 0:
        print('Jogador ganhou')
    elif jogador == 1:
        print('Computador ganhou')
    elif jogador == 2:
        print('Empate')
    else:
        print('JOGADA INVÁLIDA!')