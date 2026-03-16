import re
import sys


def main():
    print(count(input("Text: ").strip()))


def count(s):
    i = 0
    patern = r"\b(um)\b"
    matches = re.findall(patern, s, re.IGNORECASE)
    for um in matches:
        i += 1
    return i


if __name__ == "__main__":
    main()
