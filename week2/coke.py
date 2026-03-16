price = 50
coins = [25, 10, 5]

while price > 0:
    print(f"Amount Due: {price}")
    user_coin = int(input("Insert Coin: "))
    if user_coin in coins:
        price -= user_coin
    else:
        continue
    
if price < 0:
    print(f"Change Owed: {price * -1}")
else:
    print(f"Change Owed: {price}")
