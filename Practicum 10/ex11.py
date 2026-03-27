n = int(input())

def issimple(a):
    """
    Determines whether a number is prime.
    :param a: number
    :return: boolean
    """
    countdel = 0
    for nums in range(1, a+1):
        if a % nums == 0:
            countdel += 1
    if countdel == 2:
        return True
    return False

def simplenums(n):
    """
    Prints all prime numbers from 1 to N.
    :param n: number
    :return: None
    """
    resnums = []

    for nums in range(1, n+1):
        if issimple(nums):
            resnums.append(nums)

    print(*resnums)

simplenums(n)
