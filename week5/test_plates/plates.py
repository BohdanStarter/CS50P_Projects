def main():
    plate = input("Plate: ").strip()
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    if 2 <= len(s) <= 6 and s[0:2].isalpha() and not s.startswith("0", 2 , 6) and s.isalnum() and not (s[len(s)//2].isnumeric() and any(c.isalpha() for c in s[len(s)//2 + 1 : 7])):
        return True
    else:
        return False

if __name__ == "__main__":
    main()
