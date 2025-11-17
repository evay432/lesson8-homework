import logging
from datetime import datetime


logging.basicConfig(level=logging.INFO, filename="info_log.txt", filemode="w")


today = datetime.now().strftime("%Y-%m-%d")

logging.info(f"Поточна дата: {today}")

print("Повідомлення записано у лог.")

#2
import logging

logging.basicConfig(level=logging.ERROR, filename="error_log.txt", filemode="w")

try:
    number = int(input("Введіть число: "))
except Exception as e:
    logging.error(f"Помилка перетворення числа: {e}")
    print("Сталася помилка! Перевірте лог-файл.")

#3
def login(username, password):
    correct_username = "admin"
    correct_password = "12345"

    try:
        assert username == correct_username and password == correct_password
        print("Вхід виконано успішно")
    except AssertionError:
        print("Невірне ім'я користувача або пароль")

# Перевірка
name = input("Введіть ім'я користувача: ")
pwd = input("Введіть пароль: ")

login(name, pwd)
