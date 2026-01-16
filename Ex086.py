lista = [[],[],[]]
cont = 0
for  c in lista:
    while len(lista[0]) <= 2:
        lista[0].append(int(input(f'Digite um valor para [{cont}, {len(lista[0])}]:')))
    cont += 1
    while len(lista[1]) <= 2:
        lista[1].append(int(input(f'Digite um valor para [{cont}, {len(lista[1])}]')))
    cont += 1
    while len(lista[2]) <= 2:
        lista[2].append(int(input(f'Digite um valor para [{cont}, {len(lista[2])}]')))
print('-=' * 30)
for c in lista[0]:
    print(f'[ {c:^5} ]', end='')
print()
for c in lista[1]:
    print(f'[ {c:^5} ]', end='')
print()
for c in lista[2]:
    print(f'[ {c:^5} ]', end='')




