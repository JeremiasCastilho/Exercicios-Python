n = 0
soma = 0
qt = 0
while n != 999:
    n = int(input('Digite um número [999 para parar]: '))
    if not n == 999:
        soma += n
        qt += 1
print('Você digitou {} números e a soma entre eles foi: {}' .format(qt,soma))
