def main ():
    x = str(input())
    print(convert(x))

def convert(x):
    return x.replace(':)', '🙂').replace(':(', '🙁')


main()
