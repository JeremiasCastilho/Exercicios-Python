l1 = float(input('Digite o comprimento do primeiro lado:'))
l2 = float(input('Digite o comprimento do segundo lado:'))
l3 = float(input('Digite o comprimento do terceiro lado:'))
if l1+l2>l3 and l2+l3>l1 and l3+l1>l2:
    print('Os segmentos acima podem formar um triângulo.')
else:
    print('Os segmentos acima não podem formar um triângulo.')
