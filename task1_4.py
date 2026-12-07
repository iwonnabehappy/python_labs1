while True:
    num = input("Введите число: → ")
    
    if num == "exit":
        print("Выход из программы...")
        break
        
    clean_num = num.lstrip('-')
    if clean_num.isdigit():
        print(f"В этом числе {len(clean_num)} цифры.")
    else:
        print("Ошибка: данные не являются числом.")
