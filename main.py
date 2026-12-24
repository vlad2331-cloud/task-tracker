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
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")
    

    elif choice == "2":
        task = input("Введи новую задачу: ")
        if task == "":
            print("Ошибка: задача не может быть пустой")
        else:
            tasks.append(task)
            with open("tasks.json", "w", encoding="utf-8") as file:
                json.dump(tasks, file, ensure_ascii=False, indent=4)
            print("Задача добавлена")
    
    elif choice == "3":
        try:    
            task_num = int(input("Введите номер задачи для удаления: "))
            if 1 <= task_num <= len(tasks):
                tasks.pop(task_num - 1)

                with open("tasks.json", "w", encoding="utf-8") as file:
                    json.dump(tasks, file, ensure_ascii=False, indent=4)
                print("Задача удалена")

            else:  
                print("Такой задачи нет в списке")     
                
        except ValueError: 
            print("Ошибка нужно ввести число")
    
    elif choice == "0":
        print("Выход")
        break

    else:
        print("Ошибка")


