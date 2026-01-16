def fatorial(num,vf=False):
    r = 1
    for c in range(num,0,-1):
        if vf == True:
            print(f'{c} ', end='')
            if c > 1:
                print('x', end=' ')
            else:
                print('=', end=' ')
        r *= c
    return r


print(fatorial(4,vf=True))