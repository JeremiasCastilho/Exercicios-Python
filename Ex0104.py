def LeiaInt(num):
    r = input(f'{num} ')
    while not r.isnumeric() == True:
        print('\033[0;31mERRO! Digite um número válido!\033[m')
        r = input(f'{num} ')
    return r




n = LeiaInt('Digite um número: ')
print(f'Você acabou de digitar o número {n}')

