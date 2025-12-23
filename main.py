import sys

from stats import get_characters_count, get_num_words, sort_characters_count


def get_book_text(bookPath: str) -> str:
    with open(bookPath) as f:
        text = f.read()
        return text


def main():
    if len(sys.argv) <= 1:
        print("Usage: python3 main.py <path_to_book>")
        return sys.exit(1)

    print("============ BOOKBOT ============")
    book = sys.argv[1]
    print(f"Analyzing book found at {book}...")
    text = get_book_text(book)
    num_words = get_num_words(text)
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for entry in sort_characters_count(get_characters_count(text)):
        if not entry[0].isalpha:
            continue

        print(f"{entry[0]}: {entry[1]}")


main()
