from calculator import Calculator

def calculate(cal):
    
    num1 = int(input("Enter frist Number : "))
    num2 = int(input("Enter Seccond Number : "))
    operation = str(input("Enter the Operation : "))

    result = cal.get_calculation(num1, num2, operation)
    print(f"The Answer is : {result} \n")
    

cal = Calculator()
while(True):
    calculate(cal=cal)
    need_to_close = str(input("\nDo you want to do another Calculation (Y/N) : "))
    
    # IF NEED TO CLOSE USER CAN CLOSE THIS 
    if need_to_close == "N" or need_to_close == "n" :
        print("Thank You for Use the My Calculator\nHave A nice day!\n")
        break