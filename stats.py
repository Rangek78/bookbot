def count_words(text):
    return len(text.split())

def count_chars(text) -> dict[str, int]:
    text = text.lower()
    char_dict = {}
    for char in text:
        if char in char_dict:
            char_dict[char] += 1
        else:
            char_dict[char] = 1
    return char_dict

def chars_dict_to_sorted_list(char_dict: dict[str, int]) -> list[tuple[str, int]]:
    unsorted_list = []
    for key in char_dict:
        unsorted_list.append({"char": key, "num": char_dict[key]});
    sorted_list = sorted(unsorted_list, reverse=True, key=sort_on);
    return sorted_list

def sort_on(items: tuple[str, int]) -> int:
    return items["num"]

