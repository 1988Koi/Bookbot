def count_words(txt):
	words = txt.split()
	return len(words)

def counter(txt2):
    letterf = {}
    for char in txt2:
        char = char.lower()
        if char not in letterf:
            letterf[char] = 1
        else:
            letterf[char] += 1
    return letterf

def sort_on(txt3):
    return txt3[1]

def chars_dict_to_sorted_list(txt4):
    tuplelist = []

    for char in txt4:
        countings = txt4[char]
        tuplelist.append((char, countings))

    finalist = sorted(tuplelist, key=sort_on, reverse=True)

    return finalist