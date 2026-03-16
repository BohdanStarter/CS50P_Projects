import pyfiglet
import random
import sys

try:
    if len(sys.argv) == 1:
        print(pyfiglet.figlet_format(input("Input: "), font=random.choice(pyfiglet.FigletFont.getFonts())))
    elif (sys.argv[1] == "-f" or sys.argv[1] == "--font") and pyfiglet.FigletFont(sys.argv[2]):
        print(pyfiglet.figlet_format(input("Input: "), font=sys.argv[2]))
    else:
        sys.exit("Invalid usage")
except (IndexError, pyfiglet.FontNotFound):
    sys.exit("Invalid usage")
