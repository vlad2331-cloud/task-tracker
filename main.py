while True:
    print("/n1 - Показать задачи")
    print("2 - Добавить задачи")
    print("3 - Удалить задачи")
    print("0 - Выход")

    choice = input("Выбери действие: ")
    if choice == "1":
        print("Показываю задачи")

    elif choice == "2":
        print("Добавляю задачи")

    elif choice == "3":
        print("Удаляю задачи")

    elif choice == "0":
        print("Выход")
        break

    else:
        print("Ошибка")