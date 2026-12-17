"""Процедура для абстрактной интерпретации."""


def procedure(x):
    if x < 0:
        a = -x
    else:
        a = x
    b = 2 * a
    c = b + 1
    d = -c
    e = d - 1
    f = c + e
    g = 2 * f
    h = e + b
    i = h + 1
    j = c * c
    return a, b, c, d, e, f, g, h, i, j

if __name__ == '__main__':
    x = int(input('Введите целое число x: '))

    for name, value in zip('xabcdefghij', (x,) + procedure(x)):
        if value > 0:
            sign = '+'
        elif value < 0:
            sign = '-'
        else:
            sign = '0'

        parity = 'чётное' if value % 2 == 0 else 'нечётное'

        print(f'{name} = {value}, знак: {sign}, {parity}')
