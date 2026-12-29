print("hi")

#legb  local enclosed global built in scopes
x=5 #global
def outer():
    x=10 #outer
    def inner():
        x=15 #inner
        print(x)
    return inner
outer()()


#decorators
def deco(fun):
    def wrapper(*args,**kwargs):
        print("before")
        print(args)
        result =fun(*args,**kwargs)
        print("after")
        return result
    return wrapper
@deco
def add(a,b):
    return print(a+b)
add(12,6)