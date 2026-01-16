from  datetime import date
def voto(nasc):
    idade = date.today().year - nasc
    r = ''
    if 18 <= idade < 65:
        return f'Com {idade} anos: VOTO OBRIGATÓRIO'

    elif idade >= 65:
        return f'Com {idade} anos:  VOTO OPCIONAL'
    else:
        return f'Com {idade} anos: NÃO VOTA'


print('-' * 20)
ano = int(input('Em que ano você nasceu? '))
print(voto(ano))


