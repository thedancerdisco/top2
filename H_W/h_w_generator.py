

def number_sequence(start, end, step):
    while start <= end:
        yield start
        start +=step
while True:
    try:
        user_start = int(input("введи начало диапазона, число : "))
        user_end = int(input("введи конец  диапазона, число: "))
        if user_start >= user_end :
            print('введи другойконец диапазона')
            continue


        parity =input("введи  какие числа хочешь получить odd(нечет)/even(чёт)/all(все) : ").strip().lower()
        if (user_start >= user_end) or (parity not in ["odd", 'even', 'all']) :
            raise ValueError


            # print('проверь границы диапазона или указаную команду')
    except ValueError:
        print('проверь границы диапазона или указаную команду')
    break

# включить бесконечное меню,
#  проверку , проверку на число, проверку что end>start

user_step = 2

if (user_start % 2 !=0  and parity== "even" ) or (user_start %2 == 0  and parity == "odd"):
    user_start =user_start +1


elif (user_start %2 != 0  and parity == "odd")  or (user_start %2 == 0  and parity == "even"):
    user_start =user_start

else: user_step = 1
for i in number_sequence(user_start, user_end, user_step):
        print(i)
