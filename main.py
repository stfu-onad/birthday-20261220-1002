import os

TEXT = "I saved your birthday under my dentist's name, so Greg got a heartfelt 'happy 30th, king' yesterday and you got this apology."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
