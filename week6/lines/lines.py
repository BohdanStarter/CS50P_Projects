import sys
i = 0
try:
    if sys.argv[1].endswith(".py") and len(sys.argv) == 2:
        with open(f"{sys.argv[1]}", "r") as file:
            for line in file:
                if line.strip() and not line.strip().startswith("#"):
                    i += 1
                else:
                    pass
        print(i)
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    else:
        sys.exit("Not a Python file")
except IndexError:
    sys.exit("Too few comand-line arguments")
except FileNotFoundError:
    sys.exit("File does not exist")
