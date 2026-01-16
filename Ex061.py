print('        GERADOR DE PA          ')
print('-=' * 20)
p = int(input('Primeiro termo:'))
r = int(input('Razão da PA:'))
cont = p
decimo = p + (10 - 1) * r
while cont <= decimo:
    print(cont,' -> ', end='')
    cont += r
print('FIM')

