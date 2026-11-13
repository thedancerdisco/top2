keywords = [
    'srochno',
    'vazhno',
    'nemedlenno'
]

message = input('vvedi svoi message ')
urgent = False
for key in keywords:
    if key in message.lower():
        urgent=True

print(urgent)
print(message.lower())
print(message.upper())
if urgent:
    message = "SROCHNO: "+ message.upper()
print(" обратное сообщение:  ", message)
