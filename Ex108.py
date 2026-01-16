import moeda
p = float(input('Digite o valor R$:'))
print(f'A metade de R${p:.0f},00 é: {moeda.metade(p,True)}')
print(f'O dobro de R${p:.0f},00 é: {moeda.dobro(p,True)}')
print(f'Aumentando 10% de R${p:.0f},00 fica: {moeda.aumentar(p,True)}')
print(f'Diminuindo 13% de R${p:.0f},00 fica: {moeda.diminuir(p,True)}')