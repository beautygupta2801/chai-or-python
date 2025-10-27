# def print_kwargs(name,power):
#     print("Name,",name,"Power: ",power)

# print_kwargs(power="hii",name="bt")
# # print_kwargs(name="bt")  
# print_kwargs(power="hii",name="bt",enemy="dr bt")

# how to accept multiple arguments

def print_kwargs(**kwargs):
    for key,val in kwargs.items():
        print(f"{key}:{val}")



print_kwargs(power="hii",name="bt")
print_kwargs(name="bt")  
print_kwargs(power="hii",name="bt",enemy="dr bt")        
    

