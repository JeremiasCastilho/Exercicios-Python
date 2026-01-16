def área(c,l):
    a = c * l
    print(f'A área de um térreno {c}x{l} é igual a : {a}m*2 ')


print('Controle de terrenos')
print('-' * 20)
área(float(input('Largura(m):')),float(input('Comprimento(m):')))
