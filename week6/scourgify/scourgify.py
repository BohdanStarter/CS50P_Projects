import sys
import csv

try:
    if sys.argv[1].endswith(".csv") and len(sys.argv) == 3:
        with open(f"{sys.argv[1]}", "r") as before, open(
            f"{sys.argv[2]}", "w"
        ) as after:
            reader = csv.DictReader(before)
            writer = csv.DictWriter(after, fieldnames=["first", "last", "house"])
            writer.writeheader()
            for row in reader:
                last, first = row["name"].split(",")
                writer.writerow({"first": first.strip(), "last": last.strip(), "house": row["house"]})

    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")
    else:
        sys.exit("Could not read ", sys.argv[1])
except IndexError:
    sys.exit("Too few comand-line arguments")
except FileNotFoundError:
    sys.exit("File does not exist")
