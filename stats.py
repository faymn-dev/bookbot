def get_book_text(file_path: str) -> str:
    with open(file_path) as file:
        return file.read()


def get_book_characters(content: str) -> dict[str, int]:
    characters = {}
    for char in content:
        char = char.lower()
        characters[char] = characters.get(char, 0) + 1
    return characters


def characters_to_list(characters: dict[str, int]) -> list[tuple[str, int]]:
    result = []
    for key, value in characters.items():
        result.append((key, value))
    return sorted(result, reverse=True, key=lambda value: value[1])
