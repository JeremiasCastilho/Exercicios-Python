n = int(input('Digite um número:'))
tot = 0
for c in range(1, n + 1):
    if n % c == 0:
        tot +=  1
        print('\033[33m', end='')
    else:
        print('\033[31m', end='')
    print('{} ' .format(c), end='')
print('O número {} foi divisel {} vezes' .format(n,tot), end= '')
if tot == 2:
    print(' e o número é primo.')
else:
    print(' e o número não é primo.')