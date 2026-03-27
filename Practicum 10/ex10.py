a = int(input())
b = int(input())
mn = ['1', '3', '4', '8', '9']
def numbab(a, b):
    """
    Prints all numbers in the range [a, b]
    that contain only digits from {1,3,4,8,9}.
    :param a: first number
    :param b: last number
    :return: None
    """
    nums = []

    for num in range(a, b+1):
        num1 = num
        for fig in mn:
            if str(num).count(fig) == 0:
                num1 = 0
                break
        if num1 != 0 :
            nums.append(num)

    print(*nums)

def numbba(b, a):
    """
    Prints all numbers in the range [b, a]
    that contain only digits from {1,3,4,8,9}.
    :param b: first number
    :param a: last number
    :return: None
    """
    nums = []

    for num in range(b, a + 1):
        num1 = num

        for fig in mn:
            if str(num).count(fig) == 0:
                num1 = 0
                break

        if num1 != 0:
            nums.append(num)

    print(*nums)

if a < b:
    numbab(a, b)
else:
    numbba(b, a)
