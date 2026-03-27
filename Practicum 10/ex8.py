data = input()

def newdata(data):
    """
    Converts a date/time string
    from 'MM/DD/YYYY HR:MIN:SEC'
    to 'DD.MM.YY HR(AM/PM):MIN:SEC'.
    Validates input data
    (months 1-12, days valid for month,
    hours 0-23, etc.).
    :param data: string
    :return: None
    """
    spldat1 = data.split(' ')[0].split('/')
    spldat2 = data.split(' ')[1].split(':')
    mm = spldat1[0]
    dd = int(spldat1[1])
    yyyy = spldat1[2]
    hr = 0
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
    ((sec >= 0) and (sec <= 59))):
        if mm in ['01', '03', '05', '07', '08', '10', '12']:
            if (dd > 0) and (dd < 32) and (len(spldat1[1]) == 2):
                if (int(hr) >= 0) and (int(hr) <= 12):
                    print(
                        str(dd) + '.' + mm + '.'
                        + yyyy[2:] + ' ' + hr + 'AM'
                        + ':' + spldat2[1]
                        + ':' + spldat2[2]
                    )
                elif (int(hr) >= 13) and (int(hr) < 24):
                    hr1 = str(int(hr) - 12)
                    if len(hr1) == 1:
                        print(
                            str(dd) + '.' + mm + '.'
                            + yyyy[2:] + ' ' + '0' + hr1
                            + 'PM' + ':' + spldat2[1]
                            + ':' + spldat2[2]
                        )
                    else:
                        print(
                            str(dd) + '.' + mm + '.'
                            + yyyy[2:] + ' ' + hr1 + 'PM'
                            + ':' + spldat2[1] + ':'
                            + spldat2[2]
                        )
        elif mn in ['04', '06', '09', '11']:
            if (dd > 0) and (dd < 31) and (len(spldat1[1]) == 2):
                if (int(hr) >= 0) and (int(hr) <= 12):
                    print(
                        str(dd) + '.' + mm + '.'
                        + yyyy[2:] + ' ' + hr + 'AM'
                        + ':' + spldat2[1] + ':'
                        + spldat2[2]
                    )
                elif (int(hr) >= 13) and (int(hr) < 24):
                    hr1 = str(int(hr) - 12)
                    if len(hr1) == 1:
                        print(
                            str(dd) + '.' + mm + '.'
                            + yyyy[2:] + ' ' + '0'
                            + hr1 + 'PM' + ':'
                            + spldat2[1] + ':'
                            + spldat2[2]
                        )
                    else:
                        print(
                            str(dd) + '.' + mm + '.'
                            + yyyy[2:] + ' ' + hr1
                            + 'PM' + ':' + spldat2[1]
                            + ':' + spldat2[2]
                        )
        elif mn == '02':
            if ((dd > 0) and (dd < 29)
            and (len(spldat1[1]) == 2)):
                if (int(hr) >= 0) and (int(hr) <= 12):
                    print(str(dd) + '.' + mm
                          + '.' + yyyy[2:] + ' '
                          + hr + 'AM' + ':' + spldat2[1]
                          + ':' + spldat2[2]
                    )
                elif (int(hr) >= 13) and (int(hr) < 24):
                    hr1 = str(int(hr) - 12)
                    if len(hr1) == 1:
                        print(str(dd) + '.' + mm + '.'
                              + yyyy[2:] + ' ' + '0'
                              + hr1 + 'PM' + ':'
                              + spldat2[1] + ':'
                              + spldat2[2]
                        )
                    else:
                        print(str(dd) + '.' + mm
                              + '.' + yyyy[2:] + ' '
                              + hr1 + 'PM' + ':'
                              + spldat2[1] + ':' +
                              spldat2[2]
                        )


newdata(data)