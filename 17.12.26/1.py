prices = [100, 50, 200, 150]

print(f"Самая дорогая: {max(prices)}")
print(f"Самая дешёвая: {min(prices)}")

print(f"Средняя цена: {sum(prices) / len(prices)}")
print(*prices, sep=", ")
