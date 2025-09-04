# Write a python script to create an application like Truecaller where names and
# numbers are stored. Truecaller class will have 2 methods (1st to fetch the name of a
# number and 2nd to add a new entry).

#Truecaller class
class Truecaller:

    def __init__(self):

        #Empty dict
        self.contacts={}

#add new entry to store dict  name and number
    def add_entry(self , number,name):
        if number in self.contacts:
            print (f"{number} is already exit in{self.contacts}")
        else:
            self.contacts [number]=name
            print (f"Added:{number}->{name}")

    # enter the number to get the name
    def get_name(self,number):

        return self.contacts.get(number," name is not found ")
    
 #create a class object   
result=Truecaller()

#add new entry to help of class object end enter the number and name
result.add_entry("8294401489","binda devi")
result.add_entry("9558401418","abhishek")


#fetch the name trough of number
print (result.get_name("9558401418"))  # abhishek
print (result.get_name("8294401418"))  #name is not found
      