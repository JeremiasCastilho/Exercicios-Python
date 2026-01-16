def notas(*num,sit=False):
    s = 0
    maior = 0
    menor = 0
    r = {'total':len(num)}
    for v in num:
        s += v
    med = s/len(num)
    for i, v in enumerate(num):
        if i == 0:
            maior = v
            menor = v
        else:
            if v >= maior:
                maior = v
            if v <= menor:
                menor = v
    r['Maior'] = maior
    r['Menor'] = menor
    r['Média'] = med
    if sit:
        if med >= 7:
            r['situação'] = 'Boa'
        elif med >= 4:
            r['situação'] = 'Razoável'
        else:
            r['situação'] = 'Ruim'
    return  r



resp = notas(2,3,1,2.5,9.5,sit=True)
print(resp)