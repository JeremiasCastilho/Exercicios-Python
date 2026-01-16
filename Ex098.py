from time import sleep
def contagem(i,f,p):
    print('-=' * 30)
    print(f'Contagem de {i} até {f} de {p} em {p}')


contagem(1,10,1)
for v in range(1,11,1):
    print(v,end=' ')
    sleep(0.5)
print('FIM!')
contagem(10,0,2)
for t in range(10,-2,-2):
    print(t,end=' ')
    sleep(0.5)
print('FIM!')
print('-=' * 30)
print('Agora é sua vez de personalizar a contagem!')
i = int(input('Inicio:'))
f = int(input('Fim:'))
p = int(input('Passo:'))
contagem(i,f,p)
for l in range(i,f+1,p):
    print(l,end=' ')
    sleep(0.5)
print('FIM!')
