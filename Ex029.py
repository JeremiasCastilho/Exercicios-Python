vel = float(input('Qual a velocidade que o carro atingiu?'))
if vel > 80:
    print('Multado! Você excedeu o limite permitido que é de 80 Km/h')
    multa = (vel - 80) * 7
    print('O valor da sua multa é de: {:.2f}R$' .format(multa))


else:
    print('Sua velocidade é de: {}Km/h' .format(vel))