from stats import get_num_words
from stats import get_num_characters
from stats import sort_num_characters
import sys

def main():
    #print(sys.argv)
    #print(get_book_text("books/frankenstein.txt"))
    if len(sys.argv) < 2:
        print("'Usage: python3 main.py <path_to_book>'")
        sys.exit(1)
    num_words = get_num_words(sys.argv[1])
    print(f"Found {num_words} total words")
    sort_num_characters(get_num_characters(sys.argv[1]))
    




main()