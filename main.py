from stats import count_words, count_chars, sort_list
import sys

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
        return file_contents

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    text = get_book_text(sys.argv[1])
    num_words = count_words(text)
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    dict_chars = count_chars(text)
    sorted_chars = sort_list(dict_chars)
    for dict in sorted_chars:
        print(f"{dict['char']}: {dict['num']}")
    print("============= END ===============")
    

main()