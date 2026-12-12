from stats import count_words, count_chars, chars_dict_to_sorted_list
import sys

def get_book_test(file_path):
    with open(file_path) as f:
        return f.read()

def print_report(path_to_book, word_count, sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path_to_book}...")

    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")

    print("--------- Character Count -------")
    for i in range(0, len(sorted_list)):
        if str.isalpha(sorted_list[i]["char"]):
            print(f"{sorted_list[i]["char"]}: {sorted_list[i]["num"]}")

    print("============= END ===============")

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path_to_book = sys.argv[1]
    file_contents = get_book_test(path_to_book)
    word_count = count_words(file_contents)
    dict_chars = count_chars(file_contents)
    sorted_dict_list = chars_dict_to_sorted_list(dict_chars)
    print_report(path_to_book, word_count, sorted_dict_list)

main()

