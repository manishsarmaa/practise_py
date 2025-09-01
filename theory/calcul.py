from loguru import logger

# Get the first number to start calculations
Num1 = int(input("Enter first number: "))

while True:
    operation = input("Enter operation (+, -, *, /, =): ")
    
    if operation == '=':
        print(f"Final : {Num1}")
        logger.info(f"Final calculation : {Num1}")
        break
    
    num2 = int(input("Enter second number: "))
    
    if operation == '+':
        Num1 = Num1 + num2
    elif operation == '-':
        Num1 = Num1 - num2
    elif operation == '*':
        Num1 = Num1 * num2
    elif operation == '/':
        Num1 = Num1 / num2
        
    