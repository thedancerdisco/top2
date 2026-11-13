raw = ' Anna, Boris, Vera '
room = 204
names = []
names = ' /'.join(raw.strip().split(','))
print(f'Uchastniki: {names}. Cabinet: {room}')
names1 = f'Uchastniki: {names}. Cabinet: {room}'
print (f' stroka iz spiska ', names1)
other = 'Uchastniki: {}. Cabinet: {}'.format(names , room)
print(other)
print(names1 == other)
