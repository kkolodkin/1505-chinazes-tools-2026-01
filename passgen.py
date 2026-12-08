import secrets
import string

<<<<<<< HEAD
def gen(length):
    dig = input("Использовать цифры? (д/н): ") == 'д'
    spec = input("Использовать спецсимволы? (д/н): ") == 'д'
    up = input("Использовать заглавные буквы? (д/н): ") == 'д'
    chars = string.ascii_lowercase
    password = ""
    
    if dig:
        chars += string.digits
    if spec:
        chars += "!@#$%^&*()_+-={}:|\\,./<>?~`"
    if up:
        chars += string.ascii_uppercase

    for i in range(length):
        password += secrets.choice(chars)

    return password

def usergen(): # основной модуль
    while True:
        text = input("Длина пароля (1-100): ")
        if text.isdigit() and 1 <= int(text) <= 100:
            length = int(text)
            print("Ваш пароль:", gen(length))
            break
        print("Неопознанное число")
=======
SPECIAL = "!@#\"$%^&*()_=-_+{}:|\\<>?,./;'[]`~"
MIN = 1
MAX = 100

def passgen(len, digits, special, upper):
    chars = string.ascii_lowercase
    if digits:
        chars += string.digits
    if special:
        chars += SPECIAL
    if upper:
        chars += string.ascii_uppercase

    return "".join(secrets.choice(chars) for _ in range(len))

def run():
    while True:
        userlen = input("Введите длину пароля от 1 до 100: ")
        if userlen.isdigit() and MIN <= int(userlen) <= MAX:
            len = int(userlen)
            break
        print("Неверная длина")

    digits = input("Использовать цифры? (д/н): ") == 'д'
    special = input("Использовать спецсимволы? (д/н): ") == 'д'
    upper = input("Использовать заглавные буквы? (д/н): ") == 'д'

    print("Пароль:", passgen(len, digits, special, upper))
>>>>>>> d8f522ae6e6e6b1fe3a589f6b1032ef946494c76
