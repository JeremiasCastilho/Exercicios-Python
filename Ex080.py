num = []
for c in range(0,5):
    valor = int(input('Digite um valor:'))
    if c == 0 or valor > num[len(num)-1]:
        num.append(valor)
    else:
        pos = 0
        while pos < len(num):
            if valor <= num[pos]:
                num.insert(pos,valor)
                break
            pos += 1
print('-=' * 30)
print(f'Os valores digitados em ordem na lista foram: {num}')

