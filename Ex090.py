aluno = {}
aluno['nome'] = str(input('nome:'))
aluno['Média'] = float(input(f'Média de {aluno['nome']}:'))
if aluno['Média'] >= 7:
    aluno['situação'] = 'Aprovado'
elif aluno['Média'] >= 4:
    aluno['situação'] = 'Recuperação'
else:
    aluno['situação'] = 'Reprovado'
for k, v in aluno.items():
    print(f'{k} é igual a {v}')

