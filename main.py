import json
try:
    # Пытаемся открыть и прочитать файл
    with open("tasks.json", "r", encoding="utf-8") as file:
        tasks = json.load(file)
except FileNotFoundError:
    # Если файла ещё нет — просто создаём пустой список, как раньше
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
        if task == "":
            print("Ошибка: задача не может быть пустой")
        else:
            print("Задача добавлена") 
            tasks.append(task)
            with open("tasks.json", "w", encoding="utf-8") as file:
                json.dump(tasks, file, ensure_ascii=False, indent=4)

    elif choice == "3":
        del_task = input("Введи название задачи для удаления: ")
        if del_task in tasks:
            tasks.remove(del_task)
            with open("tasks.json", "w", encoding="utf-8") as file:
                json.dump(tasks, file, ensure_ascii=False, indent=4)
            print("Задача удалена")

        else:  
            print("Такой задачи нет в списке")     

    elif choice == "0":
        print("Выход")
        break

    else:
        print("Ошибка")


