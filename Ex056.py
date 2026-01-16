soma = 0
maior = 0
maisv = ''
menos = 0
for c in range(1,5):
    print('----- {} PESSOA -----' .format(c))
    nome = str(input('Nome:'))
    idade = int(input('Idade:'))
    sexo = str(input('Sexo [M/F]:')).upper().strip()
    soma += idade
    media = soma/4
    if c == 1 and sexo == 'M':
        maior = idade
        maisv = nome
    else:
        if idade > maior and sexo == 'M':
            maior = idade
            maisv = nome
    if idade < 20 and sexo == 'F':
        menos += 1
print('A média de idade do grupo é de: {} anos.' .format(media))
print('O Homem mais velho do grupo tem {} anos e se chama {}.' .format(maior,maisv))
print('Ao todo são {} mulheres com menos de 20 anos.' .format(menos))



