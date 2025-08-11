 simple calculator program that takes two numbers and an operato
    """"""
    Asks the user for two numbers and an operation, then performs the calculation.
    """
    try:
        # Prompt the user to enter the first number.
        # The float() function converts the string input into a number with a decimal point.
        num1 = float(input("Enter the first number: "))
        
        # Prompt for the second number.
        num2 = float(input("Enter the second number: "))
        
        # Prompt for the desired mathematical operator.
        operator = input("Enter an operator (+, -, *, /): ")

        # Initialize the result variable to a default value.
        result = 0

        # Use an if-elif-else block to determine which operation to perform
        # based on the user's input for the operator.
        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            # A check to prevent a "division by zero" error.
            if num2 == 0:
                print("Error: Division by zero is not allowed.")
                # The 'return' statement exits the function early.
                return
            result = num1 / num2
        else:
            # If the user enters an invalid operator, a message is printed.
            print("Error: Invalid operator. Please use +, -, *, or /.")
            return

        # Print the final result. The f-string formats the output nicely.
        print(f"The result is: {result}")

    except ValueError:
        # This block catches errors if the user enters non-numeric input.
        print("Error: Invalid input. Please enter numbers only.")

# Call the function to start the program.
simple_calculator()

