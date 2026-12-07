import calc 

operands = []

next = True
def start():
    global next
    while(next):
        if len(operands) < 1:
            fir = input("your first operand:\n")
            operands.append(int(fir))
            confirm = input("is that all? (y/n)").strip()
            if confirm.lower() == "y" or confirm.lower() == "yes":
                next = False
                perform_calc(int(fir))
            else:
                start()
        else:
            rest = int(input("next operand:\n"))
            operands.append(rest)
            again = input("is that all? (y/n)").strip()
            if again.lower() == "y" or again.lower() == "yes":
                next = False
                perform_calc(operands)
            else:
                start()

def perform_calc(values):
    if isinstance(values,int):
        # int operations
        operation = input("what operation would you like to perform?\ne of exp - exponential\npress ENTER to return number\n").strip()
        if operation == "e" or operation == "exp":
            # power to raise number to
            index = input(f"value of power to the number {values}?\n")
            print(calc.pow(values,int(index)))
        else:
            print(f"inputted value is {values}")

    elif isinstance(values,list):
        # list operations
        operation = input("what operation would you like to perform?\na or add - addition\ns or sub - subtraction\nd or div - division\nm or mul - multiplication\n").strip()
        # add
        if operation == "a" or operation == "add":
            print(calc.add(values))
        elif operation == "s" or operation == "sub":
            print(calc.sub(values))
        elif operation == "d" or operation == "div":
            print(calc.div(values))
        elif operation == "m" or operation == "mul":
            print(calc.mul(values))
 
start()
