def boyer_moore_find(text, pattern, start=0, end=None):
    """
    An analogue of the find method
    that uses a simplified
    Boyer-Moore algorithm.
    :param text: incoming text
    :param pattern: pattern to search for
    :param start: starting index
    :param end: ending index
    :return: index of first occurence of pattern in text
    """
    if end is None:
        end = len(text)
    search_text = text[start:end]
    n = len(search_text)
    m = len(pattern)
    if m == 0:
        return start
    if m > n:
        return -1
    bad_char = {char: m - i - 1 for i, char in enumerate(pattern[:-1])}
    bad_char_default = m
    i = 0
    while i <= n - m:
        j = m - 1
        while j >= 0 and pattern[j] == search_text[i + j]:
            j -= 1
        if j < 0:
            return i + start
        else:
            char = search_text[i + j]
            shift = bad_char.get(char, bad_char_default)
            i += max(1, shift - (m - 1 - j))
    return -1

def find_all_occurrences(text, pattern):
    """
    Returns a string with
    the indices of all occurrences
    separated by a comma.
    :param text: incoming text
    :param pattern: pattern to search for
    :return: a list of indices of occurrences
    """
    indices = []
    current_pos = 0
    while True:
        idx = boyer_moore_find(text, pattern, current_pos)
        if idx == -1:
            break
        indices.append(str(idx))
        current_pos = idx + 1

    return ", ".join(indices)

dna_sequence = "JFLKFATCATCATCLKATCGATCGATCG"
sub = "ATC"
first_found = boyer_moore_find(dna_sequence, sub)
all_found = find_all_occurrences(dna_sequence, sub)
print(f"Первое вхождение: {first_found}")
print(f"Все вхождения: {all_found}")