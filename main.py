import os

LINE = "We are staging a tiny strike for better pockets, fewer drops on concrete, and a hook that is not behind unopened post, so your melting groceries can picket on the porch with you."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
