import random

spisok = []
for _ in range(5):
    spisok.append(random.randint(0, 1000))

print(f"Изначальный список: {spisok}")

min_index = 0

for i in range(len(spisok)):
    if spisok[i] < spisok[min_index]:
        min_index = 1

spisok[0], spisok[min_index] = spisok[min_index], spisok[0]

print(f"Список после обмена: {spisok}")
