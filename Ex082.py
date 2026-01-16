lista = []
par = []
imp = []
while True:
    v = int(input('Digite um número:'))
    lista.append(v)
    if v % 2 == 0:
        par.append(v)
    else:
        imp.append(v)
    resp = str(input('Você quer continuar [S/N]?')).strip().upper()
    if resp == 'N':
        break
print(f'A lista completa é: {lista}')
print(f'A lista de Pares é: {par}')
print(f'A lista de ímpares é: {imp}')

#lista = []
#par = []
#imp = []
#while True:
    #lista.append(int(input('Digite o valor:')))
    #resp = str(input('Você quer continuar [S/N]?')).strip().upper()
    #if resp == 'N':
        #break
#for i, v in enumerate(lista):
    #if v % 2 == 0:
        #par.append(v)
    #else:
        #imp.append(v)
#print(f'A lista completa é: {lista}')
#print(f'A lista de Pares é: {par}')
#print(f'A lista de ímpares é: {imp}')
