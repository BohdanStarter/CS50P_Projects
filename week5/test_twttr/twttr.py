import re

def main():
    word = input("Input: ").strip()
    print(f"Output: {shorten(word)}")


def shorten(word):
    word = re.sub("[aeiouAEIOU]", "", word)
    return str(word)


if __name__ == "__main__":
    main()
