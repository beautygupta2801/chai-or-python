# think with memeory percpective

def even_generator(limit):
    # li=[]
    for i in range(2,limit+1,2):
        # li.append(i)
        # return li
        yield i
# print(even_generator(15))     
        
        
#note:
# hme bss yaad rkhna parta hai kon sa function call hua tha taki next val generate krne ke liye phir se call n kre