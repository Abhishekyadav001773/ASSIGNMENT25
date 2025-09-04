# Write a python script to update 2nd Question, change email and age to __email and
# __age.

class Profile:

    def __init__(self,name,email,age):
        self.__name=name
        self.__email=email
        self.__age=age
      

    
    def get_email(self):
        return self.__email
    


    def set_email(self,email):
        if "@" in email and "." in email:
            self.__email=email
        else:
            print ("INvalid  email input")

    def get_age(self):
        return self.__age
    

    def set_age(self,age):
        if isinstance(age,int)and age>0:
            self.__age=age

        else:
            print ("Invalid age number")

    def show_info(self):
        print (f"Name:{self.__name}")
        print (f"Email:{self.__email}")
        print (f"Age:{self.__age}")

    
print ("\n Before Update age and Email")
user=Profile("abhishek","yadavabhishek@gmail.come",23)
user.show_info()


user.set_email("Rohityadav1242@gmail.com")
user.set_age(25)

print ("\n After Update age and Email")

user.show_info()