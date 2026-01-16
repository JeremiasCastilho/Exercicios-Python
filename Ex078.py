num = []
maior = 0
menor = 0
for c in range(0,5):
    num.append(int(input(f'Digite um valor para a posição {c}:')))
    if c == 0:
        maior = num[c]
        menor = num[c]
    else:
        if num[c] > maior:
            maior = num[c]
        if num[c] < menor:
            menor = num[c]
print('=-' * 25)
print(f'Você digitou os valores {num}')
print(f'O maior valor da lista foi {maior} e sua posição foi ', end='')
for i, v in enumerate(num):
    if v == maior:
        print(f'{i}...', end='')
print()
print(f'O menor valor da lista foi {menor} e sua posição foi ', end='')
for i, v in enumerate(num):
    if v == menor:
        print(f'{i}...', end='')
print()




