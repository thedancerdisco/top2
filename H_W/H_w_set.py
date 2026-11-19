set_participant_1 = set(input("введи участников первого конкурса через пробел: ").title().split(' '))
set_participant_2 = set(input("введи участников второго конкурса через пробел: ").title().split(' '))
set_participant_3 = set(input("введи участников третьего конкурса через пробел: ").title().split(' '))

"""кто участвовал во всех трех конкурсах - пересечение множеств"""
set_all = set_participant_1&set_participant_2&set_participant_3
print(f"участники всех трех конкурсов  {set_all}")

#кто участвовал хотя бы в одном конкурсе - объединение
set_at_least_1 = set_participant_1 | set_participant_2 | set_participant_3
print(f" участники хотя бы 1 конкурса {set_at_least_1}")

'участники, которые участвовали только в одном конкурсе.'
set_only_1 = (set_participant_1.difference(set_participant_2, set_participant_3)
 | set_participant_2.difference(set_participant_1, set_participant_3)
 | set_participant_3.difference(set_participant_2, set_participant_1))
print(f" участники только одного конкурса {set_only_1}")

#участники кто участвовал в двух конкурсах
set_two=((set_participant_1 & set_participant_2)
| (set_participant_3 & set_participant_2)
| (set_participant_1 & set_participant_3))
print(f" участники двух  конкурсов: {set_two}")
