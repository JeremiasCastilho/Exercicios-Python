fator = 1
n = int(input('Qual número você quer o fatorial?'))
cont = n
print('Calculando {}! =' .format(n), end='')
while  cont > 0:
    print(' {}'.format( cont), end='')
    print(' x ' if cont > 1 else ' = ', end= '')
    fator *= cont
    cont -= 1
print('{}' .format(fator))


