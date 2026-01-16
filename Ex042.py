l1 = float(input('Informe o primeiro segmento:'))
l2 = float(input('Segundo segmento: '))
l3 = float(input('Terceiro segmento: '))
if l1+l2 > l3 and l1 +l3 > l2 and l2 + l3 > l1:
    print('os segmentos podem formar um triângulo', end='')
    if l1 == l2 == l3:
        print(' EQUILÁTERO.')
    elif l1 != l2 != l3 != l1:
        print(' ESCALENO.')
    else:
        print(' ISÓSCELES.')
else:
        print('Os segmentos não formam um triângulo.')
