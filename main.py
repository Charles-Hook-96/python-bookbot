import sys
from stats import (
    number_of_words,
    character_count
)


def display_book_report():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]

    text = get_book_txt(book_path)
    num_words = number_of_words(text)
    chars_dict = character_count(text)
    print_report(book_path, num_words, chars_dict)


def get_book_txt(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
        return file_contents


def print_report(book_path, num_words, chars_sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in chars_sorted_list:
        if not item["key"].isalpha():
            continue
        print(f"{item['key']}: {item['num']}")

    print("============= END ===============")


def main():
    display_book_report()


print(main())