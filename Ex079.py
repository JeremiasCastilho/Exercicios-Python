cont = 'S'
num = []
while cont == 'S':
    valor = int(input('Digite um valor:'))
    if valor in num:
        print('Valor duplicado não vou adicionar..')
    else:
        num.append(valor)
        print('Valor adicionado com sucesso.')
    cont = str(input('Você quer continuar [S/N]?')).strip().upper()
print('-=' * 25)
num.sort()
print(f'Você digitou os valores: {num}')


