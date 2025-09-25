#FUNCTIONS
def greet():
    print("welcome to python functions")
greet()

def greet_user(name):
    print("hello,",name)
greet_user("hero")

def add(a,b):
    print("sum is:",a+b)
add(5,10)

def introduced(name,age):
    print(f"my name is {name} and iam {age} years old.")
introduced(age=20,name="hero")

def greet(name="guest"):
    print("hello,",name)
greet()
greet("ram")