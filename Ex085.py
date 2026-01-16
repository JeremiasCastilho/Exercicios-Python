num = [[],[]]
n = 0
while True:
    n = int(input('Digite um número:'))
    if n % 2 == 0:
        num[0].append(n)
    else:
        num[1].append(n)
    resp = str(input('Você quer continuar? [S/N]')).strip().upper()
    if resp == 'N':
        break
num[0].sort()
num[1].sort()
print('-=' * 30)
print(f'Os valores pares foram: {num[0]}')
print(f'Os valores ímpares foram: {num[1]}')

