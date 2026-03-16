import re

def main():
    print(convert(input("Hours: ").strip()))


def convert(s):
    try:
        pattern = r"([0-1]?[0-9])(?:\:([0-5]?[0-9]))?\s(AM|PM)?\sto\s([0-1]?[0-9])(?:\:([0-5]?[0-9]))?\s(AM|PM)"
        matches = re.search(pattern, s)
        if matches.group(1) != None and matches.group(2) != None:
            if matches.group(3) == "AM" and matches.group(6) == "AM":
                if (int(matches.group(1)) != 12) and (int(matches.group(4)) != 12):
                    return (
                        str("{:02d}".format(int(matches.group(1))))
                        + ":"
                        + str("{:02d}".format(int(matches.group(2))))
                        + " to "
                        + str("{:02d}".format(int(matches.group(4))))
                        + ":"
                        + str("{:02d}".format(int(matches.group(5))))
                    )
                elif int(matches.group(1)) == 12 and int(matches.group(4)) != 12:
                    return (
                        "00:"
                        + str("{:02d}".format(int(matches.group(2))))
                        + " to "
                        + str("{:02d}".format(int(matches.group(4))))
                        + ":"
                        + str("{:02d}".format(int(matches.group(5))))
                    )
                elif int(matches.group(1)) == 12 and int(matches.group(4)) == 12:
                    return (
                        "00:"
                        + str("{:02d}".format(int(matches.group(2))))
                        + " to 00:"
                        + str("{:02d}".format(int(matches.group(5))))
                    )
            elif matches.group(3) == "AM" and matches.group(6) == "PM":
                if int(matches.group(1)) != 12:
                    return (
                        str("{:02d}".format(int(matches.group(1))))
                        + ":"
                        + str("{:02d}".format(int(matches.group(2))))
                        + " to "
                        + str(int(matches.group(4)) + 12)
                        + ":"
                        + str("{:02d}".format(int(matches.group(5))))
                    )
                elif int(matches.group(1)) == 12 and int(matches.group(4)) == 12:
                    return (
                        "00:"
                        + str("{:02d}".format(int(matches.group(2))))
                        + " to "
                        + str(int(matches.group(4)))
                        + ":"
                        + str("{:02d}".format(int(matches.group(5))))
                    )
                else:
                    return (
                        "00:"
                        + str("{:02d}".format(int(matches.group(2))))
                        + " to "
                        + str(int(matches.group(4)) + 12)
                        + ":"
                        + str("{:02d}".format(int(matches.group(5))))
                    )
            elif matches.group(3) == "PM" and matches.group(6) == "AM":
                return (
                    str(int(matches.group(1)) + 12)
                    + ":"
                    + str("{:02d}".format(int(matches.group(2))))
                    + " to "
                    + str("{:02d}".format(int(matches.group(4))))
                    + ":"
                    + str("{:02d}".format(int(matches.group(5))))
                )
            else:
                return (
                    str(int(matches.group(1)) + 12)
                    + ":"
                    + str("{:02d}".format(int(matches.group(2))))
                    + " to "
                    + str(int(matches.group(4)) + 12)
                    + ":"
                    + str("{:02d}".format(int(matches.group(5))))
                )
        elif (
            matches.group(1) != None
            and matches.group(2) == None
            and matches.group(5) == None
        ):
            if matches.group(3) == "AM" and matches.group(6) == "AM":
                return (
                    str("{:02d}".format(int(matches.group(1))))
                    + ":00 to "
                    + str("{:02d}".format(int(matches.group(4))))
                    + ":00"
                )
            elif matches.group(3) == "AM" and matches.group(6) == "PM":
                if int(matches.group(1)) != 12 and int(matches.group(4) != 12):
                    return (
                        str("{:02d}".format(int(matches.group(1))))
                        + ":00 to "
                        + str(int(matches.group(4)) + 12)
                        + ":00"
                    )
                elif int(matches.group(1)) == 12 and int(matches.group(4)) == 12:
                    return (
                    "00:00 to "
                    + matches.group(4)
                    + ":00"
                    )
                else:
                    return (
                    "00:00 to "
                    + str(int(matches.group(4)) + 12)
                    + ":00"
                    )
            elif matches.group(3) == "PM" and matches.group(6) == "AM":
                return (
                    str(int(matches.group(1)) + 12)
                    + ":00 to "
                    + str("{:02d}".format(int(matches.group(4))))
                    + ":00"
                )
            else:
                return (
                    str(int(matches.group(1)) + 12)
                    + ":00 to "
                    + str(int(matches.group(4)) + 12)
                    + ":00"
                )

    except:
        raise ValueError


if __name__ == "__main__":
    main()
