
import country
import bik
import caesar
import cite
import fact
import guessnum
import joke
import krnol
import passgen
import pokemon
import quiz
import rand
import randomadvice
import trans
import tsuefa
def print_menu():
    print(
'''
============================
Menu options
1. Exit
 
2. Камень-ножниыцы-бумага
3. Переводчик
4. Случайный совет
5. Генератор случайных чисел
6. Игра Викторина
7. Это что за покемон
8. Генератор паролей
9. Крестики нолики
10. Случайная шутка о программистах
11. Игра угадай число
12. Случайный факт
13. Случайный совет
14. Шифрование/дешифрование
15. Быки и коровы
16. Информация о стране
============================
''')

print("Hello! Welcome to Chinazes Tools!")

while 1:
    print_menu()
    user_choice = input("Select a menu option number: ")
    print()
    
    if user_choice == '1':
        test.run()
    elif user_choice == '16':
        country.run()
    elif user_choice == '5':
        rand.rand()
    elif user_choice == '2':
        tsuefa.run()
    elif user_choice == '3':
        trans.run()
    elif user_choice == '4':
        randomadvice.run()
    elif user_choice == '6':
        quiz.run()
    elif user_choice == '8':
        passgen.run()
    elif user_choice == '9':
        krnol.play_game()
    elif user_choice == '10':
        joke.run()
    elif user_choice == '7':
        pokemon.run()
    elif user_choice == '11':
        guessnum.run()
    elif user_choice == '15':
        bik.play()
    elif user_choice == '12':
        fact.run()
    elif user_choice == '14':
        caesar.run()
    elif user_choice == '13':
        cite.run()
    elif user_choice == '17':
        print("Bye!")
        break
    else:
        print("Invalid choice. Try again.")
