n = cont = soma = maior = menor = 0
continuar = 'S'
while continuar == 'S':
    n = float(input('Digite um número: '))
    soma += n
    cont += 1
    if cont == 1:
        maior = n
        menor = n
    else:
        if n > maior:
            maior = n
        if n < menor:
            menor = n
    continuar = str(input('Você quer continuar? [S/N]')).upper().strip()[0]
média = soma / cont
if continuar != 'N':
    print('Operação inválida')
else:
    print('Você digitou {} números e sua média é: {:.2f}' .format(cont,média))
    print('O maior valor foi {:.2f} e o menor foi {:.2f}.' .format(maior,menor))


