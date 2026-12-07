num = input("Введите число: ")

if num.isdigit() and int(num) > 0:
    number = int(num)
    if number % 2 == 0:
        print(f"Число {number} является четным")
    else:
        print(f"Число {number} не является четным")
else:
    print("Ошибка: введено не число")
