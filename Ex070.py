parada = 'S'
nome = npbarato = ''
preço = produtocaro = soma = preçobarato = 0
cont = 1
while True:
    nome = str(input('Nome do produto: '))
    preço = float(input('Preço: R$'))
    while cont == 1:
        npbarato = nome
        preçobarato = preço
        cont += 1
    soma += preço
    if preço > 1000:
        produtocaro += 1
    if preço < preçobarato:
        npbarato = nome
        preçobarato = preço
    parada = ' '
    while parada not in 'SN':
        parada = str(input('Você quer continuar [S/N]:')).strip().upper()[0]
    if parada == 'N':
        break
print(f'O total da compra foi R${soma:.2f}')
print(f'Temos {produtocaro} produtos custando mais de R$1000.00.')
print(f'O produto mais barato foi {npbarato} que custa R${preçobarato:.2f}')

