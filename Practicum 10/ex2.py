def fib():
    """
     Prints the first N numbers
     of the Fibonacci sequence.
    :return: None
    """
    n = int(input())
    a1 = 1
    a2 = 1
    fibrow=[a1, a2]
    if n == 1:
        print(a1)
    elif n == 2:
        print(*fibrow)
    else:
        for i in range(3, n + 1):
            a3 = a1 + a2
            a1 = a2
            a2 = a3
            fibrow.append(a3)
    print(*fibrow)

fib()