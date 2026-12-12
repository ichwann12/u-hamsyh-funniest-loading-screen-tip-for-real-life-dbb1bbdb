import os

TIP = (
    "Tip: If the smoke alarm chirps at 3 a.m., you have entered a boss "
    "fight armed only with a chair and one dying battery."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(TIP + "\n")


if __name__ == "__main__":
    main()
