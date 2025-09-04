# Write a python script to create a Calculator 2.0 class with 2 methods for multiplication
# and division of 2 values and inherit it from the Calculator class.

class Calculator2_0:

    def Multiplication(self, num1, num2):
        return num1*num2
    
    def Division(self, num1,num2):
        return num1/num2

class Calculator(Calculator2_0):

    def add(self,number1,number2):
        return  number1+number2
    
    def Subtract(self,number1,number2):
        return number1 - number2

Result=Calculator()

print (f"Addition:{Result.add(6,7)}")
print (f"Subtract:{Result.Subtract(12,7)}")
print (f"Multiplication:{Result.Multiplication(10,10)}")
print (f"Division:{Result.Division(100,10)}")