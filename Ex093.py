atleta = {'nome':str(input('Nome do jogador'))}
lista = []
total = 0
quantidade = int(input(f'Quantas partidas {atleta['nome']} jogou? '))
while len(lista) < quantidade:
    lista.append(int(input(f'Quantos gols na partida {len(lista)}:')))
for g in lista:
    total += g
atleta['gols'] = lista[:]
atleta['total'] = total
print('-=' * 30)
print(atleta)
print('-=' * 30)
for i, v in atleta.items():
    print(f'o campo {i} tem o valor {v}')
print('-=' * 30)
print(f'O jogador {atleta['nome']} jogou {quantidade} partidas')
for i, v in enumerate(lista):
    print(f'  => Na partida {i}, fez {v} gols. ')
print(f'Foi um total de {atleta["total"]} gols.')