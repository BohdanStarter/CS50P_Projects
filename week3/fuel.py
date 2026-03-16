while True:
    fraction = str(input("Fraction: ")).strip()
    try:
        x, y = fraction.split("/")
        result = int(round(int(x) / int(y) * 100))
        if int(x) >= 0 and int(y) > 0:
              if int(x) <= int(y):
                    print(end="")
              else:
                    continue
        else:
              continue
    except ValueError:
            continue
    except ZeroDivisionError:
            continue
    else:
          if result <= 1:
                print("E")
                break
          elif result >= 99:
                print("F")
                break
          else:
                print(f"{result}%")
                break
