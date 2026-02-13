s = str(input("Введите число: "))

for a in s:
    if a in '123456789abcedf':
        print("Число корректно")
        break
    else:
        print("Число некоректно")
