from functools import wraps
def my_decorator(func):    #it takes a function as an argument means a function is taking another function as an argument
    @wraps(func)    #this will preserve the original function's metadata BASICALLY COPIES THE ATTRIBUTES FROM FUNC INTO WRAPPER
    def wrapper():
        print("Before function runs")
        func()       #it calls the original function greet()
        print("After function runs")
    return wrapper

@my_decorator
def greet():
    print("Hello from decorators class from chaicode")


greet()
print(greet.__name__)