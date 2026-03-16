from datetime import date, datetime
import sys


def main():
    birthdate = get_date()
    print(f"{convert_to_words(calculate_minutes(birthdate))} minutes")


def get_date():
    try:
        b_date = str(input("Date of Birth: ")).strip()
        year, month, day = b_date.split("-")
        b_date = datetime(int(year), int(month), int(day), 0, 0, 0)
        return b_date
    except:
        sys.exit("Invalid input")


def calculate_minutes(d):
    today = str(date.today())
    year, month, day = today.split("-")
    today = datetime(int(year), int(month), int(day), 0, 0, 0)
    return int((today - d).total_seconds() // 60)


def convert_to_words(min):
    if min == 0:
        return "Zero"

    nums = [
        "",
        "One",
        "Two",
        "Three",
        "Four",
        "Five",
        "Six",
        "Seven",
        "Eight",
        "Nine",
        "Ten",
        "Eleven",
        "Twelve",
        "Thirteen",
        "Fourteen",
        "Fifteen",
        "Sixteen",
        "Seventeen",
        "Eighteen",
        "Nineteen",
    ]
    tens = [
        "",
        "",
        "Twenty",
        "Thirty",
        "Forty",
        "Fifty",
        "Sixty",
        "Seventy",
        "Eighty",
        "Ninety",
    ]

    separators = ["", "Thousand,", "Million,", "Billion,"]

    result = ""
    position = 0
    while min > 0:
        if min % 1000 != 0:
            remains = min % 1000
            temp = ""
            if remains >= 100:
                temp = nums[remains // 100] + " Hundred "
                remains %= 100
            if remains >= 20:
                temp += tens[remains // 10]
                remains %= 10
                if 0 < remains < 10:
                    temp = temp + "-"
                else:
                    temp = temp + " "
            if remains > 0:
                temp += nums[remains] + " "

            temp += separators[position] + " "

            result = temp + result
        min //= 1000
        position += 1

    return result.strip().capitalize()


if __name__ == "__main__":
    main()
