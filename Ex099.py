from  time import sleep
def maior(*n):
    m = 0
    cont = 0
    print('-=' * 30)
    print('Analisando os valores passados...')
    for v in n:
        while cont == 0:
            m = v
            cont += 1
        if v >= m:
            m = v
        print(f'{v}',end=' ')
        sleep(0.5)

    print(f'Foram informados {len(n)} valores ao todo.')
    print(f'O maior valor informado foi {m}')



maior(2,9,4,5,7,1)
maior(4,7,0)
maior(1,2)
maior(6)
maior()