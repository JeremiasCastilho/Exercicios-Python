pessoas = dict()
geral = []
soma = 0
while True:
    for c in range(0,1):
        pessoas['nome'] = str(input('Nome:')).strip().upper()
        pessoas['sexo'] = str(input('Sexo: [M/F]')).strip().upper()
        while pessoas['sexo'] not in 'MmFf':
            print('ERRO! Por favor digite apenas M ou F.')
            pessoas['sexo'] = str(input('Sexo: [M/F]')).strip().upper()
        pessoas['idade'] = int(input('Idade:'))
        soma += pessoas['idade']
        geral.append(pessoas.copy())
    parada = str(input('Você quer continuar? [S/N]')).strip().upper()
    while parada not in 'SsNn':
        print('ERRO! Por favor digite apenas S ou N.')
        parada = str(input('Você quer continuar? [S/N]')).strip().upper()
    if parada == 'N':
        break
media = soma/len(geral)
print('-=' * 30)
print(f'A) Ao todo temos {len(geral)} pessoas cadastradas.')
print(f'B) A média de idade é {media:.2f} anos')
print('C) As mulheres cadastradas foram ',end='')
for p in geral:
    if p['sexo'] == 'F':
        print(p['nome'], end=' ')
print()
print('D) A lista das pessoas que estão acíma da média: ')
for p in geral:
    if p['idade'] >= media:
        print('    ',end='')
        for k, v in p.items():
            print(f'{k} = {v}; ', end='')
        print()
print('<<ENCERRADO>>')