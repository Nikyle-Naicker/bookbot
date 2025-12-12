def get_book_text(book_path):
    with open(book_path) as f:
        book_contents = f.read()
        return book_contents

def get_num_words(book_path):
    book = get_book_text(book_path).split()
    count = 0
    for word in book:
        count += 1
    return count

def get_num_characters(book_path):
    book = get_book_text(book_path)
    all_characters = list(book)
    character_list = set()
    character_dict = dict()
    for character in all_characters:
        character_list.add(character.lower())
    for character in character_list:
        character_dict[character.lower()] = 0
    for character in all_characters:
        if(character.lower() in character_dict):
            character_dict[character.lower()] += 1
    return character_dict
    #for character in character_dict:
        #character_num = character_dict[character.lower()]
        #print(f"'{character}': {character_num} ")

def sort_on(character_dict):
    return character_dict.items()

def sort_num_characters(character_dict):
    sort_on(character_dict)
    val_based = {k: v for k, v in sorted(character_dict.items(), key=lambda item: item[1], reverse=True)}
    for character in val_based:
        character_num = val_based[character.lower()]
        print(f"{character}: {character_num}")

