def get_num_words(text):
    return len(text.split())

def get_character_count(text):
    res = {}
    for char in text:
        char = char.lower()
        if char in res:
            res[char] += 1
        else:
            res[char] = 1
    return res

def sort_on(items):
    return items["num"]

def sorted_character_count(char_dict):
    char_list=[]
    for char, count in char_dict.items():
        if char.isalpha():
            char_list.append({"char": char, "num": count})
    char_list.sort(reverse=True, key=sort_on)
    return char_list