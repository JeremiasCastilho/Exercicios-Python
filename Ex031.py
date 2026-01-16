k = float(input('Quantos Km tem a sua viagem? '))
print('Você esta prestes a começar uma viagem de {}Km' .format(k))
if k <= 200:
    preço = (k * 0.50)
    print('O valor da passagem é: R${:.2f}' .format(preço))
else:
    preço = (k*0.45)
    print('O valor da passagem é: R${:.2f}' .format(preço))








