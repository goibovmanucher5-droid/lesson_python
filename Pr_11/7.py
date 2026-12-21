numbers = [10, 20, 30, 40, 50]

chiclo = int(input("Введи число: "))

found = False

for i in range(len(numbers)):
    if numbers[i] == chiclo:
        print(i)
        found = True
        break

if not found:
    print("Такого числа нет")
