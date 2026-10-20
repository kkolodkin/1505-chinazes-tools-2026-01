import secrets
import string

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
