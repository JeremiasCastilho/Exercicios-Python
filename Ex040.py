n1 = float(input('Qual a primeira nota?'))
n2 = float(input('Qual a segunda nota?'))
m = (n1 + n2)/2
if m >= 7:
    print('Você está aprovado, Parabéns sua média é {:.1f}.' .format(m))
elif m > 5:
    print('Você está em recuperação! Sua média é: {:.1f}' .format(m))
else:
    print('Você foi reprovado! sua média é: {:.1f}' .format(m))



