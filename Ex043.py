peso = float(input('Digite o seu peso: (Kg)'))
altura = float(input('Digite a sua altura: (m)'))
imc = peso/(altura ** 2)
if imc < 18.5:
    print('Seu IMC é: {:.1f} e você está ABAIXO DO PESO.' .format(imc))
elif 18.5 <= imc < 25:
    print('Seu IMC é: {:.1f} e você está no PESO IDEAL.' .format(imc))
elif 25 <= imc < 30:
    print('Seu IMC é: {:.1f} e você está com SOBREPESO. ' .format(imc))
elif 30 <= imc < 40:
    print('Seu IMC é: {:.1f} e você está com OBESIDADE.' .format(imc))
else:
    print('Seu IMC é: {:.1f} e você está com OBESIDADE MORBIDA.' .format(imc))


