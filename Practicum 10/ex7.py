a = int(input('Натуральное число A: '))
b = int(input('Натуральное число B: '))
n = int(input('Число N: '))

def prnt(a, b, n):
    """
    Prints all common multiples
    of A and B that do not exceed N,
    in ascending order.
    :param a: first number
    :param b: second number
    :param n: number of common multiples
    :return: None
    """
    commul = []

    for j in range(a, n+1, a):
        if j % b == 0:
            commul.append(j)

    print(*commul)

prnt(a, b, n)