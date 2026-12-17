try:
    num1 = int(input("Введите первое число: "))
    num2 = int(input("Введите второе число: "))

    result = num1 + num2
    print("Результат сложения:", result)

except ValueError:
    print("Ошибка! Вы ввели некорректные данные. Нужно вводить целые числа.")
