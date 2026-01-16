cont = 3
fim = int(input('Quantos números você quer mostrar? '))
print('0 -> 1 -> ', end='')
pt = 0
st = 1
while cont <= fim:
    t = pt + st
    print(t, ' -> ', end= '')
    pt = st
    st = t
    cont += 1
print('Fim')
