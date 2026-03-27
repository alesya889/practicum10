line = input()

def sms(line):
    """
    Checks message length and returns
    the message truncated to 160 characters
    if needed.
    :param line: message
    :return: message truncated to 160 characters
    """
    if len(line) < 160:
        return line
    else:
        return line[:160]

print(sms(line))
