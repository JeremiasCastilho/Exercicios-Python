menor = 0
maior = 0
for c in range(1,6):
    peso = float(input('Digite o peso da {} pessoa:' .format(c)))
    if c == 1:
        menor = peso
        maior = peso
    if peso < menor:
            menor = peso
    if peso > maior:
        maior = peso
print('O maior peso lido foi: {:.1f}' .format(maior))
print('O menor peso lido foi: {:.1f}' .format(menor))




