grocery = {}

while True:
    try:
        item = str(input()).strip().upper()
        if item in grocery:
            grocery[item] = grocery.get(item) + 1
            continue
        else:
            grocery[item] = 1
    except EOFError:
        break
    else:
        grocery = dict(sorted(grocery.items()))

for key in grocery:
    print(grocery[key], key)
