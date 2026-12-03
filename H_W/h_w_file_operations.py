import os
from datetime import datetime
# создание файла с проверкой на существование
file_name = 'notes.txt'
def create_file(file_name):
    if not(os.path.exists(file_name)):
        with open(file_name, "w", encoding="utf-8") as f:
            print('файл для заметок создан или очищен')


# добавление заметки с проверкой на непустую строку
def add_note(file_name):
    note =""
    while note == "":
        note = input("Введите заметку: \n>")
        if note=="":
            print("выввели пустую строку, попробуйте еще раз")
            continue
        with open(file_name, "a", encoding="utf-8") as f:
            f.write(note + "\n")
            print("вы ввели заметку")


# просмотр файла

def view_notes(file_name):
    file = os.stat(file_name)
    try:
        with open(file_name, "r", encoding="utf-8") as f:
            if file.st_size == 0:
                print("Файл с заметками пуст")
            else:
                for i, line in enumerate(f,1):
                    print(f" {i}. {line.rstrip("\n")}")
                print(f"дата посленей заметки { datetime.fromtimestamp(file.st_mtime)}")
                print (f'размер фала -{file.st_size} байт')
    except FileNotFoundError :
        print ("Файл не найдет")
    except OSError :
        print ('Ошибка доступа или  ввода/ вывода')
