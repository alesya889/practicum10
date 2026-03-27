stroka = input()

def line(stroka):
    """
     Counts and prints the total
     number of vowels and consonants
     in a Russian sentence.
    :param stroka: a string containing
    the text to analyze
    :return: None
    """
    vowels = 'уеэоаыяиюё'
    consonants = 'йцкнгшщзхфвпрлджчсмтб'
    vcount = 0
    ccount = 0

    for i in stroka:
        if i.lower() in vowels:
            vcount += 1
        if i.lower() in consonants:
            ccount += 1

    print('Гласных:', vcount)
    print('Согласных:', ccount)

line(stroka)
