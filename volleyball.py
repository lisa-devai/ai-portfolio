command_name = input("Введите название вашей команды: ")
our_score = int(input("Введите количество очков нашей команды: "))
other_score = int(input("Введите количество очков команды соперника: "))

print(command_name)
print("Очки нашей команды:", our_score)
print("Очки команды соперника:", other_score)

if our_score > other_score:
    print(command_name, "выиграла сет🔥")
elif our_score == other_score:
    print("Сейчас счет равный👻")
else:
    print(command_name, "проиграла сет😓")