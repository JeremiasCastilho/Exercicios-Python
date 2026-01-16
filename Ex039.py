from datetime import date
nascimento = int(input('Em que ano você nasceu?'))
idade = date.today().year - nascimento
if idade < 18:
    dif = 18 - idade
    print(' Sua idade é : {} anos. Você vai precisar se alistar em {} ano(s).' .format(idade,dif))
elif idade == 18:
    print('Sua idade é : {} anos. Você precisa se alistar esse ano.'.format(idade))
else:
    dif = idade - 18
    print('Sua idade é: {} anos. Você passou {} ano(s) do prazo para se alistar.' .format(idade,dif))





