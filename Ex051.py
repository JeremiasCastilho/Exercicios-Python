print('='*20)
print('10 Termos de uma PA')
print('='*20)
i = int(input('Primeiro termo: '))
p = int(input('Razão: '))
décimo = i + (11-1) * p
for c in range(i,décimo,p):
    print('{}' .format(c), end=' -> ')
print('Acabou')
