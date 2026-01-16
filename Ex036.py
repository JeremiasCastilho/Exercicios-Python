casa = float(input('Valor da casa: R$'))
salario = float(input('Quanto recebe? R$'))
anos = int(input('Em quantos anos vai pagar?'))
prestacao = casa/(anos * 12)
minímo = salario * 30 / 100
print('Para pagar uma casa de R$ {:.2f} em {} anos. ' .format(casa,anos), end='')
print('a prestação será de {:.2f}.' .format(prestacao))
if prestacao <= minímo:
    print('Empréstimo pode ser concedido! Parabéns.')
else:
    print('Empréstimo NEGADO!')



