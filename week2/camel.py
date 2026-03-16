camel_case = str(input("camelCase: ")).strip()

# iteration for each character in the string
for c in camel_case:
    if c.isupper():
        print(f"_{c.lower()}", end="")
    else:
        print(c, end="")

print()
