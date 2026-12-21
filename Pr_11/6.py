clovo = list(input("Введите слово: ").lower())

obrat_clovo = clovo[::-1]

print(f"Обратное слово: {obrat_clovo}")

if clovo == obrat_clovo:
    print("Это палиндром")
else:
    print("Это не палиндром")
