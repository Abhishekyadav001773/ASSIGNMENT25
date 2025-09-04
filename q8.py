# Write a python script to create a SmartPhone class by inheriting Calculator 2.0 and
# Phone Class.


# creating  Calculator2_0 
class Calculator2_0:

    def Multiplication(self, num1, num2):
        return num1*num2
    
    def Division(self, num1,num2):
        return num1/num2

# Creating Phone Class 
class Phone:

    def Calling (self):
        print ("Calling is activate")

    def sms(self):
        print ("SMS is activate")


# creating Smartphone class and inherit  calculator2_0 and phone class in Smartphone class
class SmartPhone(Calculator2_0,Phone):

    def Features(self):
        print ("TouchScreen interface")
        print ("Internet connectivity")
        print ("Browsing and aap")
        print ("Camera photo and videos")

Result=SmartPhone()
Result.Features()
Result.Multiplication(4,5)
Result.Division(100,10)
Result.Calling()
Result.sms()


