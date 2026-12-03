tasks = []
while True:
    command=input("введи команду: ").strip().lower()
    if command == "add":
        print(type(command))
        task = input("введи задачу")
        tasks.append(task)
        print('задача добавлена')
    elif command=="remove":
        if len(tasks) ==0:
            print("список задач пуст")
            continue
        index = input("введи индекс")
        try:
            index = int(index)
            if (index)>0 and index<=len(tasks):
                tasks.pop(index)
            else :
                print ("нет задачи с таким номером")
        except ValueError:
            print("введи  число")
    elif command=="list":
        if len(Tasks) ==0:
            print("список задач пуст")
            continue
        print("список задач")
        for i, task in enumerate(tasks):
           print(f"{i}. {task}")
    elif command=="exit":
        print("выход из программы")
        break
    else:
        print('неизвестная команда')
