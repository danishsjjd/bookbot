def get_num_words(text: str) -> int:
    words = text.split()
    return len(words)


def get_characters_count(text: str) -> dict[str, int]:
    characters_count: dict[str, int] = {}

    for char in text.lower():
        characters_count[char] = characters_count.get(char, 0) + 1

    return characters_count


def sort_characters_count(characters_count: dict[str, int]) -> list[tuple[str, int]]:
    key_values = list(characters_count.items())
    key_values.sort(reverse=True, key=lambda x: x[1])
    return key_values
