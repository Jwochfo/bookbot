import sys

from stats import get_num_words
from stats import get_num_of_characters
from stats import sort_list

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
        return file_contents

def main():
    if len(sys.argv) != 2:
        print(f"Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    else:

        filepath = sys.argv[1]

        book_text = get_book_text(filepath)
        num_of_words = get_num_words(book_text)
        num_of_characters = get_num_of_characters(book_text)
        returned_list = sort_list(num_of_characters)
    
        print(f"============ BOOKBOT ============")
        print(f"Analyzing book found at {filepath}...")
        print(f"----------- Word Count ----------")
        print(f"Found {num_of_words} total words")
        print(f"--------- Character Count -------")
        for x in returned_list:

            tmp_str = x["char"]

            if tmp_str.isalpha() == True:
                print(f"{x["char"]}: {x["num"]}")


        print(f"============= END ===============")
    

main()