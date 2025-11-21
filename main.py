def main():
    #print(get_book_text("books/frankenstein.txt"))
    num_words = get_num_words("books/frankenstein.txt")
    print(f"Found {num_words} total words")

def get_book_text(book_path):
    with open(book_path) as f:
        book_contents = f.read()
        return book_contents

def get_num_words(book_path):
    word_list = get_book_text(book_path).split()
    count = 0
    for word in word_list:
        count += 1
    return count


main()