import moeda
p = float(input('Digite o valor R$:'))
print(f'A metade de {p} é: {moeda.metade(p)}')
print(f'O dobro de {p} é: {moeda.dobro(p)}')
print(f'Aumentando 10% de {p} fica: {moeda.aumentar(p)}')
print(f'Diminuindo 13% de {p} fica: {moeda.moeda(moeda.diminuir(p))}')