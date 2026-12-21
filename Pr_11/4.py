marxs = [5, 4, 3, 5, 2, 5, 4, 3, 5, 5]
colvo_5 = 0
colvo_2 = 0

for i in marxs:
    if i == 5:
        colvo_5 += 1
    elif i == 2:
        colvo_2 += 1

print(f"Количество 5: {colvo_5}")
print(f"Количество 2: {colvo_2}")
