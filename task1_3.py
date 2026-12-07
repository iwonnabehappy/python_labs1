age_input = input("Введите ваш возраст: ")

if age_input.isdigit():
    age = int(age_input)
    if age >= 18:
        print("Вы совершеннолетний.")
    else:
        print("Вы несовершеннолетний.")
elif age_input.lstrip('-').isdigit():
    print("Ошибка: возраст не может быть отрицательным!")
else:
    print("Ошибка: введено не число!")
