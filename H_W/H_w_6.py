reestr = {} 

while True:
    print("выбери команду")
    user_input = input(" 1. Добавить участника - введи add\n" \
    " 2. Удалить участника - введи remove\n " \
    "3. Просмотреть всех участников с их интересами - введи list\n " \
    "4. Выйти из программы введи - exit\n ").lower().strip()
    if user_input == 'add':
        key = input("введи имя и фамилию через пробел: ").title().split(' ')
        while len(key)<5:
            print("введи имя и фамилию полностью")
            key = input("введи имя и фамилию через пробел: ").title().split(' ')
        
        add_user_key = tuple(input("введи имя и фамилию через пробел: ").title().split(' '))
        
        add_user_value = set(input(f"введи интересы  через пробел: {add_user_key} ").split(' '))
        reestr[add_user_key] = set(add_user_value)
    elif user_input == 'remove':
        
        add_user_key =tuple( input("введи имя и фамилию через пробел кого хочешь удалить из списка:  ").title().split(' '))
        result = reestr.pop(add_user_key, "Такого участника нет")
        if result != "Такого участника нет":
            print("Удаление прошло успешно")
        else: 
            print(result)
        
# этот блок готов
    elif user_input == 'list':
        print("вывожу список участников и их интересы")
        for key, value in reestr.items():
            print(key, value)
        
# этот блок готов    
    elif user_input == 'exit':
        print("вы выбрали завершение программы, до свидания!")
        break
# этот блок готов
    elif not user_input:
        print("вы ничего не ввели. введите команду из списка ")
# этот блок готов
    else: print("вы ввели команду не из списка. Попробуйте еще раз")


