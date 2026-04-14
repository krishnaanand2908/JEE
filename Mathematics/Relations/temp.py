# def decorator(func):
#     def wrapper():
#         print("before")
#         func()
#         print("after")
#     return wrapper

def decorator(func):   
    print("before")
    func()
    print("after")
    

@decorator
def greet()->None:
    print(f"Hello")
    
greet()