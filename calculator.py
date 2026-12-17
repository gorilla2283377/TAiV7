"""Вариант 12: остаток от деления целого числа на 5."""


def zero():
    return 0


def successor(n):
    return n + 1


def predecessor(n):
    return 0 if n == 0 else n - 1


def next_remainder(r):
    return zero() if r == 4 else successor(r)


def remainder_natural(n):
    if n == 0:
        return zero()
    return next_remainder(remainder_natural(predecessor(n)))


def negative_remainder(r):
    return (0, 4, 3, 2, 1)[r]


def f(x):
    if type(x) is not int:
        raise TypeError('Аргумент должен быть целым числом')
    if not -500 <= x <= 500:
        raise ValueError('Допустимый диапазон: от -500 до 500')
    if x < 0:
        return negative_remainder(remainder_natural(-x))
    return remainder_natural(x)


if __name__ == '__main__':
    try:
        x = int(input('Введите целое число x: '))
        print(f'f({x}) = {f(x)}')
    except ValueError as error:
        print(error)
