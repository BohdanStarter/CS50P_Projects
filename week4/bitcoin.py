import requests
import sys

url = "https://rest.coincap.io/v3/price/bysymbol/BTC?apiKey=120242531c047abfd3c49f3ba5c6ee243390ba232c888c36c59c2a1a9bbd96bc"

try:
    price = requests.get(url).json()
    price = price['data']
    amount = float(price[0]) * float(sys.argv[1])
    # price = float(97845.0243)
    # amount = float(price) * float(sys.argv[1])
    print(f"${amount:,.4f}")

except requests.RequestException:
    sys.exit("No response")

except IndexError:
    sys.exit("Missing command-line argument")

except ValueError:
    sys.exit("Command-line argument is not a number")

