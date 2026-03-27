price = float(input('Стоимость покупки: '))
discard = bool(input('Есть дисконтная карта? '))
holiday = bool(input('Сегодня праздник? '))

def resprice(price, discard, holiday):
    """"
    Calculates the final price after
    applying all applicable discounts.
    :param price: the price
    :param discard: whether or not to discard
    :param holiday: whether or not to holiday
    :return: final price
    """
    percent = 0
    if discard:
        percent += 5
    if holiday:
        percent += 3
    if price > 30000:
        percent += 10
    elif price > 20000:
        percent += 7
    elif price > 15000:
        percent += 5
    elif price > 5000:
        percent += 3
    if percent > 15:
        return round(price * (1 - 15 / 100), 2)
    elif percent != 0:
        return round(price * (1 - percent / 100), 2)
    else:
        return round(price, 2)

print(resprice(price, discard, holiday))
