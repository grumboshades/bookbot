def count_words(book_text: str) -> int:
    num_words = len(book_text.split())
    return f"Found {num_words} total words"

def count_chars(book_text: str) -> dict[str, int]:
    char_count = {}
    for char in book_text:
        if char.lower() not in char_count:
            char_count[char.lower()] = 1
        else:
            char_count[char.lower()] += 1
    return char_count

def sort_on(tuple: tuple[str, int]) -> int:
    return tuple[1]

def chars_dict_to_sorted_list(char_count: dict[str, int]) -> list[tuple[str, int]]:
    tuple_list = []
    for char in char_count:
        char_tuple = (char, char_count[char])
        tuple_list.append(char_tuple)
    
    return sorted(tuple_list, reverse=True, key=sort_on)


