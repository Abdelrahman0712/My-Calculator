import arabic_reshaper
from bidi.algorithm import get_display


def ar(text):
    reshaped_text = arabic_reshaper.reshape(text)
    return get_display(reshaped_text)


print(ar("اهلا بك في (احسبني شكرا)"))

history = []
again = "yes"

try:
    with open("Calculation history.txt", "r", encoding="utf-8") as file:
        print("---Previous History---")
        print(file.read())
except FileNotFoundError:
    print("No previous history found.")

while again == "yes":
    try:
        First_number = float(input("Enter first number: "))
        Second_number = float(input("Enter second number: "))
    except ValueError:
        print("Error: Please enter numbers only")
        continue
    Operation = input("Choose operation( 1: +| 2: -| 3: *| 4: /| 5: %)")

    if Operation == "1":
        result = First_number + Second_number
        print(result)
        history.append(f"{First_number} + {Second_number} = {result}")
    elif Operation == "2":
        result = First_number - Second_number
        print(result)
        history.append(f"{First_number} - {Second_number} = {result}")
    elif Operation == "3":
        result = First_number * Second_number
        print(result)
        history.append(f"{First_number} * {Second_number} = {result}")
    elif Operation == "4":
        if Second_number == 0:
            print("cannot divide by zero")
        else:
            result = First_number / Second_number
            print(result)
            history.append(f"{First_number} / {Second_number} = {result}")
    elif Operation == "5":
        if Second_number == 0:
            print("cannot divide by zero")
        else:
            result = First_number % Second_number
            print(result)
            history.append(f"{First_number} % {Second_number} = {result}")
    else:
        print("Bad choice")
    again = input("Do you want calculate again? (yes/no)").lower().strip()

print("\n---Calculation History---")
for line in history:
    print(line)

with open("Calculation history.txt", "a", encoding="utf-8") as file:
    for line in history:
        file.write(line + "\n")
print("History saved to Calculation history.txt!")

print(ar("شكرا لاستخدامك (احسبني شكرا)"))
