tasks = []
while True:
    print("\n1 - Показать задачи")
    print("2 - Добавить задачи")
    print("3 - Удалить задачи")
    print("0 - Выход")

    choice = input("Выбери действие: ")
    if choice == "1":
        if not tasks:
            print("Список задач пуст") 
        else: 
            for task in tasks:
                print(task)
    

    elif choice == "2":
        task = input("Введи новую задачу: ")
        tasks.append(task)
        print("Задача добавлена")

    elif choice == "3":
        del_task = input("Введи название задачи для удаления: ")
        if del_task in tasks:
            tasks.remove(del_task)
            print("Задача удалена")

        else:  
            print("Такой задачи нет в списке")     

    elif choice == "0":
        print("Выход")
        break

    else:
        print("Ошибка")


