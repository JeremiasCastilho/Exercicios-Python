print('        GERADOR DE PA          ')
print('-=' * 20)
p = int(input('Primeiro termo:'))
r = int(input('Razão da PA:'))
cont = 1
pt = p
termos = 10
total = 0
while termos != 0:
    total = total + termos
    while cont <= total:
        print(pt,' -> ', end='')
        cont += 1
        pt += r
    print('PAUSA')
    termos = int(input('Quantos termos você quer mostrar a mais?'))



