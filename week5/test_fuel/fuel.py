def main():
    fraction = str(input("Fraction: ")).strip()
    print(gauge(convert(fraction)))


def convert(fraction):
      x, y = fraction.split("/")
      if int(x) < int(y) and int(y) > 0 and int(x) >= 0:
            result = int(round(int(x) / int(y) * 100))
            return int(result)
      elif int(y) == 0:
           raise ZeroDivisionError
      else:
           raise ValueError


def gauge(percentage):
      if percentage <= 1:
            return "E"
      elif percentage >= 99:
            return "F"
      else:
           return f"{percentage}%"


if __name__ == "__main__":
    main()
