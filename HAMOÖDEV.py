def atm(balance):

    while True:

        print("\n1- Deposit")
        print("2- Withdraw")
        print("3- Show Balance")
        print("4- Exit")

        choice = input("Choose: ")

        if choice == "1":

            amount = float(input("Enter amount: "))
            balance += amount
            print("Money deposited")

        elif choice == "2":

            amount = float(input("Enter amount: "))

            if amount > balance:
                print("Not enough balance")

            else:
                balance -= amount
                print("Money withdrawn")

        elif choice == "3":

            print("Current balance:", balance)

        elif choice == "4":

            return balance

        else:
            print("Invalid choice")


def main():

    final_balance = atm(1000)

    print("Final balance:", final_balance)


main()

def word_count(text):

    words = text.lower().split()

    counts = {}

    for word in words:

        if word in counts:
            counts[word] += 1

        else:
            counts[word] = 1

    return counts


def main():

    sentence = input("Enter a sentence: ")

    result = word_count(sentence)

    for key, value in result.items():
        print(key, ":", value)


main()

def student_system():

    students = {}

    while True:

        print("\n1- Add Student")
        print("2- Show Students")
        print("3- Search Student")
        print("4- Exit")

        choice = input("Choose: ")

        if choice == "1":

            name = input("Student name: ")
            grade = input("Student grade: ")

            students[name] = grade

        elif choice == "2":

            for name, grade in students.items():
                print(name, "->", grade)

        elif choice == "3":

            name = input("Search student: ")

            if name in students:
                print("Grade:", students[name])

            else:
                print("Student not found")

        elif choice == "4":

            break

        else:
            print("Invalid choice")


student_system()

import random

def password_generator(length):

    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ123456789"

    password = ""

    for i in range(length):

        random_char = random.choice(chars)

        password += random_char

    return password


def main():

    length = int(input("Password length: "))

    result = password_generator(length)

    print("Generated password:", result)


main()

def login_system():

    username = "admin"
    password = "1234"

    attempts = 3

    while attempts > 0:

        user = input("Username: ")
        pw = input("Password: ")

        if user == username and pw == password:

            print("Login successful")
            return True

        else:

            attempts -= 1
            print("Wrong information")
            print("Remaining attempts:", attempts)

    return False


def main():

    result = login_system()

    if not result:
        print("Account locked")


main()

def decimal_to_binary(num):

    binary = ""

    while num > 0:

        remainder = num % 2
        binary = str(remainder) + binary
        num = num // 2

    return binary


def main():

    number = int(input("Enter decimal number: "))

    result = decimal_to_binary(number)

    print("Binary:", result)


main()

def is_palindrome(word):

    word = word.lower()

    if word == word[::-1]:
        return True

    else:
        return False


text = input("Kelime gir: ")

result = is_palindrome(text)

print(result)

def longest_word(sentence):

    sentence = sentence.lower()
    words = sentence.split()

    longest = words[0]

    for word in words:

        if len(word) > len(longest):
            longest = word

    return longest


text = input("Cümle gir: ")

result = longest_word(text)

print("En uzun kelime:", result)