import os

TEXT = "Crisp potato gnocchi dry 4 minutes, gloss with miso whisked into starchy water, drizzle sesame oil: chewy, salty-nutty, silky like ramen-shop sauce."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(TEXT + "\n")
    os.chmod(output_path, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
