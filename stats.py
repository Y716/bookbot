def count_words(text):
    num_words = len(text.split())
    return num_words

def count_chars(text):
    text = text.lower()
    dict_chars = {}
    for c in text:
        if c in dict_chars:
            dict_chars[c] += 1
        else:
            dict_chars[c] = 1
    return dict_chars

def sort_on(items):
    return items["num"]

def sort_list(dict_chars):
    sorted_list = []
    for key, value in dict_chars.items():
        dict_value = {}
        dict_value["char"] = key
        dict_value["num"] = value
        sorted_list.append(dict_value)
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list