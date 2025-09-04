# Write a python script to add the new method in SmartPhone class which accepts
# Truecaller object as a parameter and call the fetch method of Truecaller.

class Truecaller:

    def __init__(self):

        #Empty dict
        self.contacts={}

#add new entry to store dict  name and number
    def add_entry(self , number,name):
        self.contacts[number]=name
          
      

    # enter the number to get the name
    def get_name(self,number):

        return self.contacts.get(number," name is not found ")
    
class SmartPhone:
     #model name Samsung
    def __init__(self,model):
        self.model=model
    
    def Search_contact(self,Truecaller_obj,number):
        name=Truecaller_obj.get_name(number)
        print (f"Searching:{self.model}")
        print (f"Number:{number}:name:{name}")

result=Truecaller()
result.add_entry("9558401418","Abhishek Yadav")
result.add_entry("7487298424","Rohit Yadav")


result1=SmartPhone("Samsung")
#passing the truecaller object as parameter in SmartPhone
print (result1.Search_contact(result,"9558401418"))
print (result1.Search_contact(result,"673465276434"))
