# Write a python script to create a Profile class with 3 attributes (name, email, age).

class Profile:

    def __init__(self,name,email,age):
        self.name=name
        self.email=email
        self.age=age
      

    def Display_info(self):
        print (f"{self.name}:{self.email}:{self.age}")

user=Profile("abhishek","yadavabhishek@1881gmail.come",25)
user.Display_info()