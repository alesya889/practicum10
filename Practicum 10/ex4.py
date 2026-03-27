Pay = int(input())

def make_payment(P):
    """
    Processes a credit card payment
    and prints whether it was successful.
    :param P: credit card payment
    :return: None
    """
    while (P < 20) or (P > 1000):
        print('Повторите попытку')
        P = int(input())
    if (20 <= P) and (P <= 1000):
        print('Успех')

make_payment(Pay)