# Задание 1. Деление чисел
# Попроси пользователя ввести два числа и разделить первое на второе.
# Обработай исключение деления на ноль (ZeroDivisionError) и выведи понятное сообщение.
# try:
# user1 = float(input("Введите первое число: "))
# user2 = float(input("Введите второе число: "))
# result = user1 / user2
# print('Результат деления: ', result)
# except ZeroDivisionError:
# print("Ошибка: делить на ноль нельзя.")

# Задание 2. Преобразование строки в число
# Попроси пользователя ввести число.
# Преобразуй введённое значение в int.
# Если пользователь ввёл не число, обработай исключение ValueError и выведи сообщение об ошибке.
# try:
# a = int(input("Введите число: "))
# except ValueError:
# print('Ошибка введено не число')

# Задание 3. Чтение файла
# Попробуй открыть файл data.txt для чтения.
# Если файла нет, обработай исключение FileNotFoundError и выведи сообщение “Файл не найден”.
# try:
# with open("data.txt", "r") as file:
# content = file.read()
# print(content)
# except FileNotFoundError:
# print("Файл не найден")

# Задание 4. Индекс списка
# Создай список из 5 элементов.
# Попроси пользователя ввести индекс для доступа к элементу.
# Обработай исключение IndexError, если индекс выходит за пределы списка.
# spicok = [1, 2, 3, 4, 5]
# try:
# user = int(input('Введите индекс: '))
# print("Элемент списка по индексу", user, ":", spicok[user])
# except IndexError:
# print('Индекс вышел за пределы списка')

# Задание 5. Математические операции
# Попроси ввести два числа и операцию (+, -, *, /).
# Обработай:
# деление на ноль,
# неверный ввод числа,
# неизвестную операцию.
# try:
#     user1 = float(input("Введите первое число: "))
#     user2 = float(input("Введите второе число: "))
#     result = user1 / user2
#     result = user1 * user2
#     result = user1 - user2
#     result = user1 + user2
#     print('Результат деления: ', result)
#     print('Результат умножения: ', result)
#     print('Результат вычитания: ', result)
#     print('Результат сложения: ', result)
# except ZeroDivisionError:
#     print("Ошибка: делить на ноль нельзя.")
# except ValueError:
#     print('Ошибка введено не число')

# Задание 6. Конвертация в float
# Попроси ввести строку с числом с плавающей запятой.
# Обработай ValueError, если ввод некорректный, и попроси пользователя ввести снова (цикл while).
# while True:
#     user = float(input("Введите число с плаващей точкой: "))
#     try:
#         print(user)
#     except ValueError:
#         print('Некорректный ввод введите ') (Чуть не получилося)

# Задание 7. Словарь и ключ
# Создай словарь с 3 ключами.
# Попроси пользователя ввести ключ для доступа.
# Обработай KeyError, если ключа нет в словаре.
# key = {
#     "key1": "Andrey",
#     "key2": "ando",
#     "key3": "maska"
# }
# user = input("Введите ключ доступа: ")
# try:
#     print(f'Значение:  {key[user]}')
# except KeyError:
#     print('Ошибка такого ключа в словаре нет')

# Задание 8. Деление внутри функции
# Напиши функцию safe_divide(a, b), которая делит a на b.
# Обработай возможные ошибки и возвращай либо результат, либо строку с объяснением ошибки.
# def safe_divide(a, b):
#     try:
#         return a / b
#     except ZeroDivisionError:
#         return "Ошибка деление на ноль невозможно"
# try:
#     a = float(input("Введите число a: "))
#     b = float(input("Введите число b: "))
#     result = safe_divide(a, b)
# except ValueError:
#     result = "Ошибка введено не числовое значение"
# print(result)

# Задание 9. Работа с файлом и числом
# Попроси пользователя ввести имя файла и число.
# Попробуй открыть файл и прочитать число из него.
# Обработай ошибки FileNotFoundError и ValueError.
# fail = input("Введите имя файла: ")
# number = input("Введите число: ")
# try:
#     with open(fail, "r") as file:
#         content = file.read()
#         number = int(number)
#     print(content)
# except FileNotFoundError:
#     print("Файл не найден")
# except ValueError:
#     print('В файле не число')

# Задание 10. Обработка нескольких исключений
# Напиши программу, которая:
# Просит ввести число,
# Делит 100 на это число,
# преобразует результат в int.
# Обработай исключения:
# ZeroDivisionError
# ValueError
# Выведи понятные сообщения для каждого случая.
try:
    numbers = input("Введите число: ")
    num = int(numbers)
    result = 100 / num
    print(result)
except ZeroDivisionError:
    print("Ошибка на ноль делить нельзя")
except ValueError:
    print("Ошибка введено не число")