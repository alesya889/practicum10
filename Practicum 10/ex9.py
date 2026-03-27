data = input()
from datetime import datetime

def newdata(data):
    """
    Calculates the number of seconds
    elapsed since '01/01/YYYY 00:00:00'
    :param data: the input date/time string
    in 'MM/DD/YYYY HR:MIN:SEC' format
    :return: None
    """
    spldat1 = data.split(' ')[0].split('/')
    spldat2 = data.split(' ')[1].split(':')
    mm = spldat1[0]
    dd = int(spldat1[1])
    yyyy = spldat1[2]
    hr = '0'
    mn = 0
    sec = 0
    if (len(spldat2[0]) == 2 and
    len(spldat2[1]) == 2 and
    len(spldat2[2]) == 2):
        if ((int(spldat2[0]) > 0) and
        (int(spldat2[1]) > 0) and
        (int(spldat2[2]) > 0)):
            hr = spldat2[0]
            mn = int(spldat2[1])
            sec = int(spldat2[2])
        else:
            hr, mn, sec = '61', 61, 61
    if (len(str(abs(int(yyyy)))) == 4 and
    ((mn >= 0) and (mn <= 59)) and
    ((sec >= 0) and (sec <= 59)) and
    ((int(hr) >= 0) and (int(hr) < 24))):
        firstdate = datetime(int(yyyy), 1, 1, 0, 0, 0)
        seconddate = datetime(int(yyyy), int(mm), dd, int(hr), mn, sec)
        print((seconddate - firstdate).total_seconds())

newdata(data)


