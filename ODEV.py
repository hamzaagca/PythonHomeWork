def even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

def main():
    num = int(input("Enter a number: "))
    result = even_odd(num)
    print("Result:", result)

main()

def square(num):
    return num * num

def main():
    num = int(input("Enter a number: "))
    result = square(num)
    print("Square is:", result)

main()

def grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"

def main():
    score = int(input("Enter your score: "))
    result = grade(score)
    print("Grade:", result)

main()

def to_upper(text):
    return text.upper()

def main():
    text = input("Enter text: ")
    result = to_upper(text)
    print("Uppercase:", result)

main()

def factorial(num):
    result = 1
    for i in range(1, num + 1):
        result *= i
    return result

def main():
    num = int(input("Enter a number: "))
    print("Factorial:", factorial(num))

main()

def find_min(a, b):
    if a < b:
        return a
    else:
        return b

def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Min number is:", find_min(a, b))

main()

def check_number(num):
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"

def main():
    num = int(input("Enter a number: "))
    print(check_number(num))

main()

def average(a, b):
    return (a + b) / 2

def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Average:", average(a, b))

main()