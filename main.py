import os

LINE = (
    "All night I'm your soulmate; by morning you're karate-chopping me "
    "flat and calling it making the bed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
