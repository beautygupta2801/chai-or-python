# decorator 🎯 What is a Decorator (in simple words)?
'''
A decorator in Python is a function that modifies another function or class, without changing its actual code.

👉 Think of it like wrapping a function to add extra behavior before or after it runs.'''

# ----------------  Q1-timing  function execution
# write a decorator that measures time a fun take to excute


'''import time

def timer(func):
    def wrapper(*args,**kwargs):
        start=time.time()
        result=func(*args,**kwargs)
        end=time.time()
        print(f"{func.__name__} ran in {end-start} time")
        return result
    return wrapper

    

def example_function(n):
    time.sleep(n)
    
example_function(2)  '''

# heyy no we want to make timer function toll  
# hm function ke andr function bnate hai uske andr hmara funct call hota hai
'''import time

def timer(func):
    def wrapper(*args,**kwargs):
        start=time.time()
        result=func(*args,**kwargs)
        end=time.time()
        print(f"{func.__name__} ran in {end-start} time")
        return result
    return wrapper

    
@timer
def example_function(n):
    time.sleep(n)
    
example_function(2) '''



# ------------Q2--Debugging function Calls-----------------

# create a decorator to print the function name and the values of its arguments every time the function is called
# pure basic without arg
'''def debug(func):
    def wrapper():
        
        return func()
    
    return wrapper
@debug   
def hello():
    print("hii")
    
hello() '''  

# with arg 
'''def debug(func):
    def wrapper(*args,**kwargs):
        return func(*args,**kwargs)
    
    return wrapper
@debug   
def greet(name,greeting="hello"):
    print(f"{greeting},{name}")
    
greet() '''


# -----------coming to main part to print arguments
'''def debug(func):
    def wrapper(*args,**kwargs):
        args_value=', '.join(str(arg) for arg in args)
        kwargs_value=', '.join(f"{k}={v}"for k,v in kwargs.items())
        print(f"calling:{func.__name__} with args {args_value} and kwargs {kwargs_value}")
        return func(*args,**kwargs)
    
    return wrapper
@debug   
def greet(name,greeting="hello"):
    print(f"{greeting},{name}")
    
greet('bt',greeting="hii") '''


# --------Q3 Cache Return Values-------------
# implement a decorator that caches the return values of a function,so that when it is called with same argument,cache val is returned  instaed of reexcuting the func

import time
def cache(func):
    cache_val={}
    print(cache_val)
    def wrapper(*args):
        if args in cache_val:
            return cache_val[args]
        result=func(*args)
        cache_val[args]=result
        return result
    return wrapper

@cache
def long_running_function(a,b):
    time.sleep(4)
    return a+b
print(long_running_function(2,3))
print(long_running_function(2,3))
    

