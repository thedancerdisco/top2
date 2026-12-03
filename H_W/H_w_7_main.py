from H_W_7_module import add_user, remove_user, show_users
reestr = {}
#   функция бесконечного вывода меню
def show_menu():
    while True:
        print("выбери и введи команду")
        user_input = int(input(" 1. Добавить участника - введи 1\n" \
        " 2. Удалить участника - введи 2\n " \
        "3. Просмотреть всех участников с их интересами - введи 3\n " \
        "4. Выйти из программы введи - 4\n "))
        if user_input == 1:
            add_user(reestr)

        elif user_input == 2:
            remove_user(reestr)
        elif user_input == 3:

            show_users(reestr)
        elif user_input == 4:
            break
        else:
            print("проверьте правильность выбора меню: можно выбрать пункты от 1 до 4. ")

show_menu()
