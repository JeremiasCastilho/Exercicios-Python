print('{:=^40}'.format(' LOJAS GUANABARA '))
preço = float(input('Qual o valor total das compras?'))
print(''' Formas de pagamento
[1] à vista dinheiro/cheque
[2] à vista cartão
[3] 2x no cartão
[4] 3x ou mais no cartão ''')
opção = int(input('Escolha uma das opções:'))
if opção == 1:
    desconto = preço * (10/100)
    preçof = preço - desconto
    print('O valor das suas compras que era {:.2f}. Agora com 10% de desconto é: {:.2f}' .format(preço,preçof))
elif opção == 2:
    desconto = preço * (5/100)
    preçof = preço - desconto
    print('O valor das suas compras que era {:.2f}. Agora com 5% de desconto é: {:.2f}' .format(preço,preçof))
elif opção == 3:
    total = preço
    parcela = total/2
    print('O total das suas compras é: {:.2f}. E o valor das suas parcelas é: {:.2f}' .format(preço,parcela))
elif opção == 4:
    juros = preço * (20/100)
    preçof = preço + juros
    totalparc = int(input('Quantas parcelas será?'))
    valorp = preçof/totalparc
    print('O valor das suas compras que era {:.2f}R$. Agora com 20% de juros é: {:.2f}R$. E o valor parcelado será de {}x de {:.2f}R$.' .format(preço,preçof,totalparc,valorp))
else:
    print('OPÇÃO INVÁLIDA! SELECIONE NOVAMENTE! ')