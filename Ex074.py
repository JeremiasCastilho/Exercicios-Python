from random import randint

valores = randint(1,10), randint(1,10), randint(1,10), randint(1,10), randint(1,10)
cont = 0
maior = 0
menor = 0
while cont < 5:
    if cont == 0:
        maior = valores[cont]
        menor = valores[cont]
    if valores[cont] > maior:
        maior = valores[cont]
    if valores[cont] < menor:
        menor = valores[cont]
    cont += 1
print(f'Os valores sorteados foram: {valores}')
print(f'O maior valor sorteado foi: {maior}')
print(f'O menor valor sorteado foi: {menor}')



