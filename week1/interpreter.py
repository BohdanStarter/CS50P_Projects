expression = input("Expression: ").strip()

x, y, z = expression.split(" ")

if y == "+":
    print(float(int(x) + int(z)))
elif y == "-":
    print(float(int(x) - int(z)))
elif y == "/" and z != "0":
    print(float(int(x) / int(z)))
elif y == "*":
    print(float(int(x) * int(z)))
else:
    print("Invalid expression")
