n = cont = mult = 0
while True:
    cont = 0
    n = int(input('Quer ver a tabuada de qual valor? '))
    if n < 0:
        break
    print('-' * 30)
    while cont < 10:
        cont += 1
        mult = n * cont
        print(f'{n} x {cont} = {mult}')
    print('-' * 30)
print('Fim')



