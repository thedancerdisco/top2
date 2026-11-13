#пользователь вводит  свое ФИО и текст письма, а программа должна автоматически добавить
# приветствие в начало и заключение в конец письма

gender=input('Ваш пол м/ж? ').lower()
text = input ("Напишите что-нибудь для отправки на почту :")
outname = input("Введите ваше имя и Фамилию: ").strip().title()
gender_Male="Уважаемый, "
gender_FeMale ="Уважаемая, "
text_thanks=outname + ", \n" + text + ", \nСпасибо за ваш ответ!  \n С уважением, " + outname

if (gender == 'м'):
    outtext = gender_Male + text_thanks
    print('\n', outtext)
elif (gender == 'ж'):
    outtext = gender_FeMale + text_thanks
    print('\n', outtext)
else :print ('Вы не указали свой пол правильно')
