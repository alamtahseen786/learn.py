# create a class 'programmer'for storing information of few programers working at microsoft
class programmer:
    company="Microsoft"
    def __init__(self,name,salary,pin):
        self.name=name
        self.salary=salary
        self.pin=pin
        
p=programmer("tahseen",1200000,486889)
print(p.name,p.salary,p.pin,p.company) 
r=programmer("tohan",1200000,486889)     
print(r.name,r.salary,r.pin,r.company)   


# write a class "calculator" capable of finding square,cube and square root of a number
class calculator:
    def __init__(self,n):
        self.n=n
        
    def square(self):
        print(f"the square is {self.n*self.n}")
            
    def cube(self):
        print(f"the cube is {self.n*self.n*self.n}")
            
    def squareroot(self):
        print(f"the squareroot is {self.n**1/2}")
                    
a=calculator(4)
a.square()   
a.cube()
a.squareroot()    

#create a class with attribute a;create an oject from it and set 'a' directly using object a =o. does this chane the class attribute 
class Demo:
    a = 4
    
o=Demo()   
print(o.a)  # prints 4 , prints class ttribute because instance attribute is not present
o.a=0       #instanse attribute is set
print(o.a)  # prints 0 , prints instance attribute because instance attribute is present

print(Demo.a)  # prints 4 , prints class attribute because instance attribute is not present in class

# answer- No, changing the attribute 'a' using the object 'o' does not change the class attribute. It creates an instance attribute 'a' for that specific object, while the class attribute remains unchanged.


# add a static method in problem 2 to greet user with hello
class calculator:
    def __init__(self,n):
        self.n=n
        
    def square(self):
        print(f"the square is {self.n*self.n}")
            
    def cube(self):
        print(f"the cube is {self.n*self.n*self.n}")
            
    def squareroot(self):
        print(f"the squareroot is {self.n**1/2}")
        
    @staticmethod
    def hello():
        print("Hello User")
                    
a=calculator(4)
a.hello()
a.square()   
a.cube()
a.squareroot()    

# write a class Trian which has methods to book a ticket ,get status(no of seats)and get fare imformation of train running under Indian Rialway
from random import randint
class Train:
    
    def __init__(self,trainNo):
        self.trainNo=trainNo
    def book(self,fro,to):
        print(f"Ticket booked for train number {self.trainNo} from {fro} to {to}")
        
    def getStatus(self):
        print(f"Train no:{self.trainNo} is running on time")
    
    def getFare(self,fro,to):
        print(f"Ticket booked for train number {self.trainNo} from {fro} to {to} is {randint(250,1000)}\n")
        
        
t = Train(12399)
t.book("rampur","delhi") 
t.getStatus()
t.getFare("rampur","delhi") 

# can you change the self parameter inside a class to something else(say "tahseen").try changing self to "slf" or "haryy" and see the effects.
 #ans- yes we can change self to slf and self to harry but we don't use it cause it is not a good practiced but the output will be intact   
    
