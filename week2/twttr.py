# import re

# def main():
#     word = input("Input: ").strip()
#     print(shorten(word))


# def shorten(word):
#     word = re.sub("[aeiouAEIOU]", "", word)
#     return str(word)


# if __name__ == "__main__":
#     main()

sentence = str(input("Input: ")).strip()
vowels = ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]

print("Output: ", end="")
for c in sentence:
    if c in vowels:
        print(end="")
    else:
        print(f"{c}", end="")

print()
