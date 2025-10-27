ask_num=int(input("enter a no: "))
import math
flag=True
for i in range(2,math.floor(math.sqrt(ask_num))+1):
    if(ask_num%i==0):
        print("Not Prime")
        flag=False
        break
if flag==True:
    print("yes prime")      