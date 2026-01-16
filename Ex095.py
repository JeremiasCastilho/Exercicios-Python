time = list()
atleta = {}
lista = []
while True:
    atleta.clear()
    atleta['Nome'] = str(input('Nome do jogador:'))
    quantidade = int(input(f'Quantas partidas {atleta['Nome']} jogou? '))
    lista.clear()
    for c in range(0,quantidade):
        lista.append(int(input(f'Quantos gols na partida {c+1}:')))
    atleta['gols'] = lista[:]
    atleta['total'] = sum(lista)
    time.append(atleta.copy())
    while True:
        resp = str(input('Quer continuar? [S/N]')).upper()[0]
        if resp in 'SN':
            break
        print('ERRO! Responda apenas S ou N..')
    if resp == 'N':
        break
print('-=' * 30)
print('cod ', end='')
for i in atleta.keys():
    print(f'{i:<15}', end='')
print()
print('-' * 40)
for k, v in enumerate(time):
    print(f'{k:>3} ', end='')
    for d in v.values():
        print(f'{str(d):<15}', end='')
    print()
print('-' * 40)
while True:
    busca = int(input('Mostrar dados de qual jogador? [999 para parar]'))
    if busca == 999:
        break
    if busca >= len(time):
        print(f'ERRO! Não existe jogador com código {busca}!')
    else:
        print(f'-- LEVANTAMENTO DO JOGADOR {time[busca]['Nome']}:')
        for i, g in enumerate(time[busca]['gols']):
            print(f'    No jogo {i+1} fez {g} gols.')
    print('-' * 40)
print('<< VOLTE SEMPRE >>')