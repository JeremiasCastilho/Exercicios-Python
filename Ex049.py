n = int(input('Digite um número para ver sua tabuada:'))
mult = 0
for c in range(1,11):
    mult = n * c
    print(n,' X ',c,': {}' .format(mult))