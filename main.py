def get_book_txt(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
        return file_contents

def number_of_words(book_text):
    book_word_count =  len(book_text.split())
    return f"Found {book_word_count} total words"

def main():
    word_count = number_of_words(get_book_txt("books/frankenstein.txt"))
    return word_count

print(main())