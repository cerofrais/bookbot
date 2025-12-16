from stats import *
import sys
def get_book_text(book_path):
    with open(book_path, 'r', encoding='utf-8') as file:
        return file.read()
    

    
if __name__ == "__main__":
    if not len(sys.argv) ==2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    num_words = get_num_words(book_text)
    print(f"Found {num_words} total words")
    char_count = get_character_count(book_text)
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    sorted_chars = sorted_character_count(char_count)
    for entry in sorted_chars:
        print(f"{entry['char']}: {entry['num']}")