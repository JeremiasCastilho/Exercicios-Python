salario = float(input('Qual o seu salário?'))
if salario > 1250:
    aumento = (salario * 10)/100
    novoSalario = salario + aumento
else:
    aumento = (salario * 15)/100
    novoSalario = salario + aumento
print('O seu salário que era no valor de: {}R$. Agora com o aumento de {}R$ passou a ser: {}R$.' .format(salario,aumento,novoSalario))
