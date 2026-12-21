n = int(input("Введите натуральное число: "))
n_list = list()

for i in range(1, n + 1):
    if i % 2 == 1:
        n_list.append(i)

print(f"Список нечётных чисел от 1 до n: {n_list}")
