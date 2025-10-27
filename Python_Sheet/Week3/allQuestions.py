#---- Q3. Handle a ZeroDivisionError using try-except.
'''def f(a,b):
    try:
        return a//b
    except():
        print("zero division error")
    
print(f(5,0))'''


#------ Q4. Write a program to handle file not found error. 
'''try:
    f=open("./fileHandling/practice2.txt")
    print(f.read())
    
except:
    print("file not found") '''   


#--------- Q5. Create a module with a function and import it in another file.
 
'''def greeting():
    print("hello")'''

#------ Q6. Use a list comprehension to filter even numbers from a list. 
'''list=[1,2,3,4,5,6]
new_list=[i for i in list if i%2==0]
print(new_list)'''
#------ Q7. Write a generator that yields even numbers up to N. 
'''def even_numbers(N):
    for i in range(2, N + 1, 2):
        yield i'''

#------Q8. Create a program to count lines and words in a file.
try:
    f=open("./fileHandling/demo.txt")
    noOfLine=0
    nOfChar=0
    noOfWords=0
    for line in f:
        noOfLine+=1 
        
        words=line.split()
        noOfWords+=len(words)
        noOfChar=len(line)
                
    print("no of lines: ",noOfLine,"no of words: ",noOfWords,"no of char: ",noOfChar)            
except:
    print("file not found")


#----- Q9. Write a program to read a CSV file and print its contents. 
import csv

with open("data.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(", ".join(row))

#------Q10. Handle multiple exceptions in a single try block.



    
        
    



'''
🔹 2. Difference between return and yield
Feature	return	yield
Ends the function immediately	✅ Yes	❌ No
Returns one value	✅	❌ (returns a generator object that gives many values over time)
Used for	One-time result	Generating a sequence of values
Memory usage	High (stores all values)	Low (produces one at a time)'''