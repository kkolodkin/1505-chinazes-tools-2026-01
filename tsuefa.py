import random

def parse(command):
    if command == "к":
        return 1
    elif command == "н":
        return 2
    elif command == "б":
        return 3
    elif command == "в":
        return 4
    else:
        return 0

def battle(a, b):
    if a == b:
        return 0
    elif (a == 1 and b == 2) or (a == 2 and b == 3) or (a == 3 and b == 1):
        return 1
    elif (a == 2 and b == 1) or (a == 3 and b == 2) or (a == 1 and b == 3):
        return 2

def run():
    while True:
        user_input = parse(input("Введите свой выбор ([к]амень, [н]ожницы, [б]умага, [в]ыход): "))
        if user_input == 0:
            print("Неверный ввод")
        else:
            if user_input == 4:
                break
            else:
                bot_input = random.randint(1, 3)
                win = battle(user_input, bot_input)
                if win == 0:
                    print("Ничья.")
                elif win == 1:
                    print("Вы победили!")
                elif win == 2:
                    print("Вы проиграли...")
# asdf
