
from itertools import tee
tasks_list = ["проснуться", "почистить зубы", "сделать зарядку", "позавтракать", "приехать на работу"]
iterator = iter(tasks_list)


while True:
    try:
        print("программа для работы с задачами")
        user_input =input("введи команду next для просмотра следующей задачи, \n"
        "   list  для просмтра всех задач \n,   exit для выхода из программы \n").strip().lower()

        if user_input == 'next':
            print("|"*20)
            print('следующая задача:')
            print("|"*20)
            print(next(iterator))
            print("|"*20)
# решена проблема одноразовости итераторов. задачи список задач и текущая задача - синхронизированы
# лист покажет только ОСТАВШИЕСЯ ЗАДАЧИ, в зависимости от того сколько раз вызывали некст
        elif (user_input)=='list':
            iter_list, iterator = tee(iterator)
            print("#"*20)
            print ("оставшиеся задачи на сегодня")
            print("#"*20)

            for i,  task in enumerate(iter_list, 1):
                print(f"№ {i}: {task}")

            print("#"*20)


        elif (user_input)=="exit":
            print("программа завершена")
            break
        else:
            print("этой команды нет в списке")
    except StopIteration:
        print("задачи закончились")
