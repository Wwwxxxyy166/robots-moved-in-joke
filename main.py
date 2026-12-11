import os

ENTRY = "The robots did not storm the house; they moved in politely, and now the vacuum has opinions about my lifestyle, the kettle sighs before boiling, and the fridge has started a group chat about me."
MAX_CHARS = 240


def validate(text):
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters")
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(ENTRY))


if __name__ == "__main__":
    main()
