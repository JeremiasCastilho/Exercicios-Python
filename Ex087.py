lista = [[0,0,0],[0,0,0],[0,0,0]]
somapar = soma3 = maior = 0
for c in range(0,3):
    for p in range(0,3):
        lista[c][p] = int(input(f'Digite um valor para [{c},{p}]'))
        if lista[c][p] % 2 == 0:
            somapar += lista[c][p]
        if p == 2:
            soma3 += lista[c][2]
        if lista[1][0] == 0:
            maior = lista[1][0]
        else:
            if lista[1][p] > maior:
                maior = lista[1][p]

print('-='*30)
for c in range(0,3):
    for p in range(0,3):
        print(f'[  {lista[c][p]:^5}  ]',end='')
    print()
print(f'A soma dos valores pares é: {somapar}')
print(f'A soma dos valores da terceira coluna é: {soma3}')
print(f'O maior valor da segunda linha é {maior}')
