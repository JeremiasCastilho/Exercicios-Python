from datetime import datetime
pessoa = dict()
pessoa['nome'] = str(input('Nome:'))
anonasc = int(input('Ano de nascimento:'))
pessoa['idade'] = datetime.now().year - anonasc
pessoa['ctps'] = int(input('Carteira de trabalho (0 não tem):'))
if pessoa['ctps'] == 0:
    print('-=' * 30)
    for i, v in pessoa.items():
        print(f'- {i} tem o valor {v}')
else:
    pessoa['contratação'] = int(input('Ano de contratação: '))
    pessoa['salário'] = float(input('Salário: R$'))
    pessoa['aposentadoria'] = pessoa['idade'] + (pessoa['contratação'] + 35) - datetime.now().year
    print('-=' * 30)
    for i, v in pessoa.items():
        print(f'- {i} tem o valor {v}')
