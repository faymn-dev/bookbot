from stats import get_book_text, get_book_characters, characters_to_list
import sys


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    text = get_book_text(book_path)

    print_header("BOOKBOT")
    print_header("Word Count", delimiter="-")
    num_words = len(text.split())
    print(f"Found {num_words} total words")

    print_header("Character Count", delimiter="-")
    characters = characters_to_list(get_book_characters(text))
    for char, count in characters:
        print(f"{char}: {count}")

    print_header("END")


def print_header(text: str, delimiter="=", length=33):
    text = f" {text} "
    delimiter_length = (length - len(text)) // 2
    padding = delimiter * delimiter_length

    pad_end = ""
    if len(text) % 2 == 0:
        pad_end = delimiter

    print(f"{padding}{text}{padding}{pad_end}")


if __name__ == "__main__":
    main()
