months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]

while True:
    try:
        date = str(input("Date: ")).strip().title()
        if int(date[0:4].find("/")) >= 1 or int(date.find(",")) >= 1:
            date = date.replace("/", " ").replace(",", " ")
            month, day, year = date.split()
            if 1 <= int(day) <= 31:
                if month in months:
                    print(
                        int(year),
                        f"{(months.index(month) + 1):02}",
                        f"{int(day):02}",
                        sep="-",
                    )
                    break
                elif 1 <= int(month) <= 12:
                    print(int(year), f"{int(month):02}", f"{int(day):02}", sep="-")
                    break
                else:
                    continue
            else:
                continue
        else:
            continue
    except ValueError:
        continue
