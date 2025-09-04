# Write a python script to update 2nd Question, add a class variable (platform) and
# create a classmethod to access it.

class Profile:
    platform="iNeuron"

    def __init__(self,name,email,age):
        self.__name=name
        self.__email=email
        self.__age=age

    def get_name(self):
        return self.__name
    
    def get_email(self):
        return self.__email
    
    def get_age(self):
        return self.__age
    

    def set_name(self,name):
        if isinstance(name,str) and name.strip():
            self.__name= name

        else:
            print ("Invalid name")


    def set_email(self,email):
        if "@" in email and "." in email:
            self.__email=email
        else:
            print ("INvalid  email input")

    def set_age(self,age):
        if isinstance(age,int)and age>0:
            self.__age=age

        else:
            print ("Invalid age number")

    def show_info(self):
        print (f"Name:{self.__name}")
        print (f"Email:{self.__email}")
        print (f"Age:{self.__age}")

     # Classmethod to access class variable
    @classmethod
    def get_University(cls):
        return cls.platform
      

 
    
print ("\n Before Update Profile")
user=Profile("abhishek","yadavabhishek@gmail.come",23)
user.show_info()

user.set_name("rohit")
user.set_email("Rohityadav1242@gmail.com")
user.set_age(25)
print ("\n Platform:",Profile.get_University())
print ("\n After Update profile")

user.show_info()
print (" Platform:",Profile.get_University())