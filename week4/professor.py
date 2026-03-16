import random

def main():
    score = 0
    i = 10
    level = get_level()
    while i != 0:
        x = generate_integer(level)
        y = generate_integer(level)
        j = 3
        while j != 0:
            try:
                answer = int(input(f"{x} + {y} = "))
                if answer == x + y:
                    score += 1
                    i -= 1
                    break
                elif answer != x + y:
                    print("EEE")
                    j -= 1
                    continue
            except ValueError:
                print("EEE")
                j -= 1
                continue
            break
        if j == 0:
            print(f"{x} + {y} = ", x + y)
            i -= 1
            continue

    print("Score: ", score)


def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level == 1 or level == 2 or level == 3:
                return level
            else:
                continue
        except ValueError:
            continue


def generate_integer(level):
    if level == 1:
        number = random.randrange(0, 10)
        return number
    elif level == 2:
        number = random.randrange(10, 100)
        return number
    elif level == 3:
        number = random.randrange(100, 1000)
        return number
    else:
        raise ValueError


if __name__ == "__main__":
    main()
