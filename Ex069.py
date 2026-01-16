conti = contm = conth =0
sexo = ''
while True:
    print('-' * 20)
    print('CADASTRE UMA PESSOA')
    print('-' * 20)
    idade = int(input('Idade:'))
    sexo = str(input('Sexo [M/F]:')).strip().upper()
    while sexo not in 'MF':
        sexo = str(input('Sexo [M/F]:')).strip().upper()[0]
    if idade > 18:
        conti += 1
    if sexo == 'M':
        conth += 1
    if sexo == 'F' and idade < 20:
        contm += 1
    parada = ' '
    while parada not in 'SN':
        parada = str(input('Você quer continuar? [S/N]')).strip().upper()[0]
    if parada == 'N':
        break
print(f'Total de pessoas com mais de 18 anos: {conti}')
print(f'Ao todos temos {conth} homens cadastrados.')
print(f'Temos {contm} mulheres com menos de 20 anos.')


