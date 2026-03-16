import re


def main():
    print(validate(input("IPv4 Address: ").strip()))


def validate(ip):
    try:
        matches = re.search(
            r"^((?:[1-9]{1,2})?(?:[0-9]))\.{1}((?:[1-9]{1,2})?(?:[0-9]))\.{1}((?:[1-9]{1,2})?(?:[0-9]))\.{1}((?:[1-9]{1,2})?(?:[0-9]))$",
            ip,
        )
        if (
            0 <= int(matches.group(1)) <= 255
            and 0 <= int(matches.group(2)) <= 255
            and 0 <= int(matches.group(3)) <= 255
            and 0 <= int(matches.group(4)) <= 255
        ):
            return True
        else:
            return False
    except AttributeError:
        return False


if __name__ == "__main__":
    main()
