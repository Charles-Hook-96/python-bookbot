def get_book_txt(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
        return file_contents


def number_of_words(book_text):
    book_text = book_text.split()
    return len(book_text)


def character_count(text):
    character_dict = {}
    for word in text:
        for char in word:
            character_dict[char.lower()] = character_dict.get(char.lower(), 0) + 1
    sorted_dict = sort_characters(character_dict)
    return sorted_dict


def sort_characters(character_dict):
    sorted_character_list = []
    for char in character_dict:
        new_dict = {"key": char.lower(), "num": character_dict[char.lower()]}
        sorted_character_list.append(new_dict)
    sorted_character_list.sort(key=lambda x: x["num"], reverse=True)
    return sorted_character_list
