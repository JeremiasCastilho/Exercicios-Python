from random import randint
cont = 0
print('=-' * 30)
print('          VAMOS JOGAR PAR OU ÍMPAR       ')
print('=-' * 30)
while True:
    jogador = int(input('Diga um valor:'))
    parouimpar = str(input('Par ou ímpar? [P/I]')).strip().upper()[0]
    computador = randint(0,10)
    soma = jogador + computador
    if parouimpar == 'P' and soma % 2 == 0:
        cont += 1
        print('-' * 20)
        print(f'Você jogou {jogador} e o computador {computador}. Total deu {soma} e foi PAR')
        print('-' * 20)
        print('Você venceu!')
        print('Vamos jogar novamente..')
    if parouimpar == 'I' and soma % 2 == 1:
        cont += 1
        print('-' * 20)
        print(f'Você jogou {jogador} e o computador {computador}. Total deu {soma} e foi ÍMPAR')
        print('-' * 20)
        print('Você venceu!')
        print('Vamos jogar novamente..')
    if parouimpar == 'P' and soma % 2 == 1:
        print('-' * 20)
        print(f'Você jogou {jogador} e o computador {computador}. Total deu {soma} e foi ÍMPAR')
        print('-' * 20)
        break
    if parouimpar == 'I' and soma % 2 == 0:
        print('-' * 20)
        print(f'Você jogou {jogador} e o computador {computador}. Total deu {soma} e foi PAR')
        print('-' * 20)
        break
print('Você perdeu!')
print(f'GAME OVER. Você venceu {cont} vezes. ')

