fim = 1
n1 = int(input('Digite o primero valor:'))
n2 = int(input('Digite o segundo valor:'))
while fim != 5:
    print('''
    [1] Somar
    [2] Multiplicar
    [3] Maior
    [4] Novos números
    [5] sair do programa  
    ''')
    fim = int(input('Digite uma das opções:'))
    if fim == 1:
        soma = n1 + n2
        print('A soma entre {} e {} é igual a: {}' .format(n1,n2,soma))
    elif fim == 2:
        mult = n1 * n2
        print('A multiplicação entre {} e {} é igual a: {}' .format(n1,n2,mult))
    elif fim == 3:
        if n1 != n2:
            maior = max(n1,n2)
            print('O maior número entre {} e {} é: {}' .format(n1,n2,maior))
        else:
            print('Os números são iguais.')
    elif fim == 4:
        n1 = int(input('Digite um novo valor:'))
        n2 = int(input('Digite outro valor:'))
    if fim > 5 or fim == 0:
        print('Opção inválida! Tente novamente.')
print('Fim')
