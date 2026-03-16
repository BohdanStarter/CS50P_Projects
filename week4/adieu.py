names = []
while True:
    try:
        names.append(str(input("Name: ").strip().title()))
    except EOFError:
        break
print()
print("Adieu, adieu, to ", end="")

for name in names:
    if len(names) <= 2 and name != names[-1]:
        print(name, end=" ")
    elif len(names) != 1 and name == names[-1]:
        print(f"and {name}")
        break
    elif len(names) > 2:
        print(name, end=", ")
    else:
        print(name)
