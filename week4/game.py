import random
import sys


def main():
    number = random.randrange(0, get_number())
    if get_guess(number):
        print("Just right!")
        sys.exit()


def get_number():
    while True:
        try:
            number = int(input("Level: "))
            if number <= 0:
                continue
            else:
                return number
        except ValueError:
            continue


def get_guess(number):
    while True:
        try:
            guess = int(input("Guess: "))
            if guess <= 0:
                continue
            elif guess < number:
                print("Too small!")
                continue
            elif guess > number:
                print("Too large!")
                continue
            else:
                return True
        except ValueError:
            continue


main()