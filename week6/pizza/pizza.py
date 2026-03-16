import sys
from tabulate import tabulate
import csv

try:
    if sys.argv[1].endswith(".csv") and len(sys.argv) == 2:
        with open(f"{sys.argv[1]}", "r") as file:
            content = csv.DictReader(file)
            print(tabulate(content, headers = "keys", tablefmt="grid"))
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    else:
        sys.exit("Not a CSV file")
except IndexError:
    sys.exit("Too few comand-line arguments")
except FileNotFoundError:
    sys.exit("File does not exist")
