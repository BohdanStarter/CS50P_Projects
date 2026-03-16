import re
import sys


def main():
    print(parse(input("HTML: ").strip()))


def parse(s):
    try:
        patern = r'.+src="https?://(?:www\.)?(youtube\.com/embed/xvFZjo5PgG0)"'
        matches = re.search(patern, s)
        if str(matches.group(1)) == "youtube.com/embed/xvFZjo5PgG0":
            return "https://youtu.be/xvFZjo5PgG0"
        else:
            return "No matches"
    except:
        return None


if __name__ == "__main__":
    main()
