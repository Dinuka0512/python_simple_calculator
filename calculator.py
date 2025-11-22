class Calculator:
    num1 = 0
    num2 = 0
    result = 0
    
    def __init__(self):
        print("\nWellcome To Calculator \nDeveloped by Dinuka Dev \n========================\n")


    def get_calculation(self, num1, num2, operation):
            
        self.num1 = num1
        self.num2 = num2
        
        match operation:
            case "+" :
                self.result = num1 + num2
            
            case "-":
                self.result = num1 - num2
            
            case "*":
                self.result = num1 * num2
                
            case "/": 
                if num1 < num2 : 
                    temp = num1
                    num1 = num2
                    num2 = temp
                    
                self.result = num1 / num2
            
            case _ :
                print("Invalid Operation Enterd!! \nThere can Only Use the \n+, -, /, * these Operations only..")
                return
        
        return self.result
     
