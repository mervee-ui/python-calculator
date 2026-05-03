print("Mini calculator started")

while True:

    exit_choice = input("Type 'q' to exit, press Enter to continue: ")
    if exit_choice == "q":
        break

    number1 = int(input("1st number: "))
    number2 = int(input("2nd number: "))

    operation = input("Choose operation (+, -, *, /): ")

    if operation == "+":
        result = number1 + number2

    elif operation == "-":
        result = number1 - number2

    elif operation == "*":
        result = number1 * number2

    elif operation == "/":
        if number2 == 0:
            print("Cannot divide by zero!")
            continue
        result = number1 / number2

    else:
        print("Invalid operation")
        continue

    print(f"Result: {number1} {operation} {number2} = {result}")

    
    
