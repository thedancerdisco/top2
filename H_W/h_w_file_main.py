from h_w_file_operations import *
while True:
    command = input("введи команду: ").strip().lower()
    if command == "add":

        add_note(file_name)
    elif command=="view" :
        view_notes(file_name)
    elif command=="create" :
            create_file(file_name)
    elif command== "exit":
        break
    else:
        print("неизвестная команда")
