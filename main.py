import sys
from stats import (
    count_words,
    count_chars,
    chars_dict_to_sorted_list
)

def get_book_text(filepath: str) -> str:
    with open(book_path) as f:
        file_contents = f.read()
    return file_contents

def print_report(book_path: str, word_count: int, sorted_char_count: list[tuple[str, int]]):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(count_words(get_book_text(book_path)))
    print("--------- Character Count -------")
    for tuple in sorted_char_count:
        if tuple[0].isalpha() == False:
            continue
        else:
            print(f"{tuple[0]}: {tuple[1]}")
    print("============= END ===============")

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
book_path = sys.argv[1]

book_text = get_book_text(book_path)
word_count = count_words(book_text)
char_count = count_chars(book_text)
sorted_char_count = chars_dict_to_sorted_list(char_count)

print_report(book_path, word_count, sorted_char_count)