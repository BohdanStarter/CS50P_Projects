def main():
    time = str(input("What time is it? ")).strip()

    time = convert(time)

    if 7 <= time <= 8:
        print("breakfast time")
    elif 12 <= time <= 13:
        print("lunch time")
    elif 18 <= time <= 19:
        print("dinner time")
    else:
        return

def convert(time):
    hours, minutes = time.split(":")
    if 0 <= float(minutes) <=60 and 0 <= float(hours) <= 24:
        time = float(hours) + (float(minutes) / 60)
        return time
    else:
        return


if __name__ == "__main__":
    main()
