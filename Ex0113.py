def leiaint(num):
    while True:
        try:
            r = int(input(f'{num} '))
        except(ValueError,TypeError):
            print('\033[0;31mERRO! Digite um número válido!\033[m')
            continue
        except(KeyboardInterrupt):
            print('Entrada de dados interrompida pelo usuário')
        else:
            return r


def leiafloat(num1):
    while True:
        try:
            resp = float(input(f'{num1} '))
        except (ValueError,TypeError):
            print('\033[0;31mERRO! Digite um número válido!\033[m')
            continue
        except(KeyboardInterrupt):
            print('Entrada de dados interrompida pelo usuário')
            return 0
        else:
            return resp



n = leiaint('Digite um número: ')
n1 = leiafloat('Digite outro número: ')
print(f'Você acabou de digitar o número inteiro {n} e o real foi: {n1}')


