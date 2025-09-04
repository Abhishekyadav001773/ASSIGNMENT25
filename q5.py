# Write a python script to create a Calculator class with 2 methods for adding and
# subtracting 2 values.

class Calculator:

    def add(self,number1,number2):
        return  number1+number2
    
    def Subtract(self,number1,number2):
        return number1 - number2
    
Result=Calculator()

print (f"Addition:{Result.add(6,7)}")
print (f"Subtract:{Result.Subtract(12,7)}")
