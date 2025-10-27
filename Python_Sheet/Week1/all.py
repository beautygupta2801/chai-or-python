

# Q5. Write a program to find the largest of three numbers. 
n1=10
n2=12
n3=20
maxi=float('-inf')
list=[n1,n2,n3]
for i in list:
    if maxi<i:
        maxi=i
print(maxi)    

#alternate

print("the largest no is: ",max(n1,n2,n3)) 
# Q6. Convert temperature from Celsius to Fahrenheit. 
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (9/5) * celsius + 32
print(f"{celsius}°C is equal to {fahrenheit}°F")
# Q7. Write a program to calculate the factorial of a number using a loop. 
# Q8. Create a program to count the number of vowels in a string. 
a="beauty"
vowel="aeiouAEIOU"
cnt=0
for char in a:
    if char in vowel:
        cnt+=1
print(cnt)     
# Q9. Write a Python script to reverse a given string. 
# Q10. Check if a number is a palindrome. 
# Q11. Write a program to find the sum of first N natural numbers. 
# Q12. Create a number guessing game. 
import random
MaxAttempt=3
flag=False
while True:
    NoToGuess=random.randint(1,20)
    attempts=0
    while attempts<MaxAttempt:
        attempts+=1
        takeNo=int(input("guess a no: "))
        if(takeNo==NoToGuess):
            print("you won")
            break
        else:print("try again u have more attempts!!")
    PlayAgain=input("enter Y/N: ")    
    if PlayAgain=="N":
        break
    else:continue
# Q13. Write a program to print all prime numbers between 1 and 100. 
import math

def checkPrime(num):
    for i in range(2,math.floor(math.sqrt(100))+1):
        if num%i==0:
            return False
        return True
L=[]
def f(n):
    for i in range(1,n+1):
        if checkPrime(i):
            L.append(i)
f(100)
print("all prime no",L)
# Q14. Check if a given year is a leap year or not. 

# ✅ Rule for Leap Year:

# A year is a leap year if:

# It is divisible by 4,
# AND

# Not divisible by 100,
# UNLESS it is also divisible by 400.

year=int(input("enter year: "))
if year%400==0 or (year%100!=0 and year%4==0):
    print("yes leap year")
else:  print("not leap year")   


# Q15. Create a program to print the Fibonacci series up to N terms.
n=5
def f(n):
    if n==0 or n==1:return 1
    return f(n-1)+f(n-2)
    
for i in range(1,n+1):
    print(f(i))








# 16. Write a program to find the GCD of two numbers. 
# Q17. Write a program to find the LCM of two numbers. 
'''import math
def gcd(fst,sec):
    if fst%sec==0:return sec
    gcd(sec,fst%sec)
    
fst=49
sec=5  
ans=gcd(40,5)  
lcm=math.floor((fst*sec)/ans)
print("lcm: ",lcm,"gcd: ",ans)'''


# <------------------vowel or consonant--->
'''vowels=['a','e','i','o','u']
ans='a'
flag=False
for char in vowels:
    if ans==char:
        flag=True
        break
if flag==False:
    print("consonant")
else:print("vowel") ''' 

#<-------------------sum of digite of no------->
'''no=1423
sum=0
while no>0:
    rem=no%10
    no//=10
    sum+=rem 
print(sum)   ''' 

# <-------------secoond largest no in a list------->
'''import sys
list =[4,5,6,3]
smax=-sys.maxsize-1
fstmax=-sys.maxsize-1
for i in list:
    if i>fstmax:
        smax=fstmax
        fstmax=i
    elif i<fstmax and i>smax:
        smax=i
        
print(fstmax,smax)   '''         





# -------------cnt no of digit in an integer-------->
'''def cntNoOfDigit(n):
    no=n
    cnt=0
    while no>0:
        rem=no%10
        no//=10
        cnt+=1
    return cnt

def armstrongSum(n,d):
    no=n
    sum=0
    while no>0:
        rem=no%10
        no//=10
        sum+=(rem**d)
        
    return sum'''

#----------------print armstrong no 1 to 1000------------>
'''for  i in range(1,1001):
    noOfDigit=cntNoOfDigit(i)
    sum=armstrongSum(i,noOfDigit)
    if sum==i:
        print(i)'''
        
    

# ---------------star pattern  in triangle---------------->
'''for i in range(3):
    for j in range(0,i+1):
        print('*',end='')
    print()    
        '''
    

# -------------calculator app using if else---------------->
'''def calculator(n1,n2,op):
    if op=='+':return n1+n2
    elif op=='-':return n1-n2
    elif op=='*':return n1*n2
    elif op=='/':return n1/n2


print(calculator(5,4,'+'))'''
        

# --------------wap to display ascii value of a character

'''str="hello"
for i in str:
    print(f"{i} -> {ord(i)}",end=' ')'''


# Q26. Convert a decimal number to binary using loops. 
'''def f(n):
    if(n==0):
        return
    rem=n%2
    f(n//2)
    print(rem,end='')  

f(16)'''

# Q27. Create a program to find the square root of a number. 
import math
print(round((math.sqrt(50)),2))




# Q30. Write a program to display the cube of the number up to an integer. 

n = int(input("Enter an integer: "))

for i in range(1, n + 1):
    print(f"Number is: {i} and cube of {i} is: {i ** 3}")
