import datetime
maior = 0
menor = 0
for c in range(1,8):
    anonasc = int(input('Em que ano a {} pessoa nasceu?' .format(c)))
    idade = (datetime.date.today().year) - anonasc
    if idade >= 18:
        maior += 1
    else:
        menor += 1
print('Ao todos tivemos {} pessoas maiores de idade.'.format(maior))
print('E tambem tivemos {} pessoas menores de idade.'.format(menor))

