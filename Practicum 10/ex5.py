def card():
    """
    Prompts the user for
    a phone card value and
    returns the total value
    with bonus
    :return: final price
    """
    price = int(input('Стоимость карты: '))
    if (price == 5) or (price == 10):
        return 'Специальные предложения не предоставляются'
    elif price == 25:
        return 28
    elif price == 50:
        return 58
    elif price == 100:
        return 120

print(card())