total_hours, days=0,0

# запрос количества учебных дней с проверкой на корректность
while True:
    try:
        days = int(input('введи количество учебных дней в неделе: ').strip())
        if (days <1) or (days >7):
            raise ValueError
        else :break
    except ValueError:
            print("введи число от 1 до 7 ")

# запрос количества часов на каждый день с проверкой на ввод
for day in range(1,days+1):
    while True:
        try:
            hours = int(input(f"сколько часов ты провел на уроках в день № {day}: ").strip())
            if hours<0 or hours >23:
                raise ValueError
            else:
                total_hours +=hours
                break
        except ValueError:
            print("введи число от 0 до 23")
print(f"всего на учебу в неделю потрачено {total_hours}  часов")
