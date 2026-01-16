lista = list()
while True:
    lista.append(int(input('Digite um valor: ')))
    resp = str(input('Você quer continuar [S/N]?'))
    if resp in 'Nn':
        break
print('-=' * 25)
print(f'Você digitou {len(lista)} elementos')
#lista.sort(reverse=True)
print(f'Os valores em ordem decrescente são: {sorted(lista,reverse=True)}')
if 5 in lista:
    print('O valor 5 faz parte da lista!')
else:
    print('O valor 5 não faz parte da lista!')

