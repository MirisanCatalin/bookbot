from stats import *
import sys

def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()

    return file_contents

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)


    path = sys.argv[1]
    answer = get_book_text(sys.argv[1])
    number = get_num_words(answer)
    printter(number,path)
#    num_words = get_num_words(answer)
#    print(f"{num_words} words found in the document")
    dic = count_characters(answer)
    sort_on(dic)

main()
