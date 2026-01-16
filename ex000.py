#n1 = float(input('Nota 1:'))
#n2 = float(input('Nota 2:'))
#M = (n1+n2)/2
#if M >= 7:
   # print(f'O aluno com a média: {M} está aprovado')
#elif M >= 4:
    #print(f'O aluno com a média {M} está em recuperação')
#else:
    #print(f'O aluno com a média {M} está reprovado')

#for c in range(10,-2,-2):
    #print(c)
import random
n1 = random.randint(1,100)
n2 = random.randint(1,100)
passo = random.randint(1,5)
#print(n1)
#print(n2)
for c in range(n1,n2,passo):
    print(c)