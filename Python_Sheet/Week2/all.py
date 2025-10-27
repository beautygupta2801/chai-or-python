# 1. Write a function to check if a number is even. 
# 2. Create a list and find the sum of all its elements. 
# 3. Write a program to find the maximum and minimum in a list. 
# 4. Create a program that removes duplicates from a list. 
'''nums=[1,8,9,6,5,3,1,6,8,9]
unique_nums=list(set(nums))
print(unique_nums)'''
# 5. Write a function to reverse a list. 
#<---slicing(most common)------------
'''def reverse_list(lst):
    return lst[::-1]
nums=[1,2,3,4,5]
print(reverse_list(nums))'''

# <------builtin reverse (inplace)
'''def reverse_list(lst):
    lst.reverse()
    return lst
nums=[1,2,3,4,5]
print(reverse_list(nums))'''
# 6. Create a tuple and access its elements. 
'''tup=(1,2,3)
for i in tup:
    print(i,end=' ')'''
# 7. Convert a list into a tuple and vice versa. 
'''tup=(1,2,3)
l=list(tup)
m=tuple([1,2,3])
print(l)
print(m)'''

# 8. Write a program to merge two dictionaries. 
'''d1={
    "fruit":"mang",
    "roll":1
}
d2={
    "name":"bt",
    "class":1
}
merged=d1|d2
print(merged)'''

# approach 2
# d1.update(d2)  #update d1 in place'''
# 9. Write a function to count the frequency of elements in a list.
nums=[1,2,3,4,5,6,4,5]
for i in nums:
    print(nums.count(i))
# 10. Create a dictionary of squares of numbers from 1 to 10. 
dict={x:x*x for x in range(1,11)}
print(dict)


# 11. Write a program to sort a list in ascending order. 
l1=[5,4,2,3,1]
l1.sort()
print(l1)
# --------descending----
l1.sort(reverse=True)
print(l1)

# ----approach 2 without modifying original using sorted---------
sorted_list=sorted(l1)
print(sorted_list)
# --2️⃣ Sorting words (strings)
# ****Python automatically sorts alphabetically:

# 3️⃣ Sorting using a rule (custom logic)----Sometimes we want special rules for sorting. For example, by length of word:
l=["aam","jamun","bana"]
l.sort(key=len)
print(l)

'''4️⃣ Sorting list of tuples (name, age)
Example: people = [("Alice", 25), ("Bob", 20)]
Want to sort by age (the 2nd item in tuple):'''
people = [("Alice", 25), ("Bob", 20), ("Charlie", 30)]
people.sort(key=lambda x:x[1])
print(people)
# 12. Create a program to check if a key exists in a dictionary. 
dict={
    "ram":20,
    "sgy":25
}
for key,val in dict.items():
    if key=="ram":
        print("yup")
        
#---2nd approach---
if "sgy" in dict:
    print("yupp")
        
if 25 in dict.values():
    print("yuppp")    
# 13. Creat]e a set and perform union, intersection, and difference. 
s1={1,2,3,6,4,5}
s2={9,7,4,2}
union=s1 | s2
print(union)
intersection=s1 & s2
print(intersection)
differnce=s1 - s2
print(differnce)

# 14. Write a function to find common elements in two lists. 
l1=[1,2,3,4,5,6,8]
l2=[1,2,3,8,9]
l1.sort()
l2.sort()
ptr1=0
ptr2=0

ans=[]
for ele in l1:
    if ele in l2 and ele not in ans:
        ans.append(ele)
print(ans) 
# 15. Write a function that returns the factorial of a number.
def factoriL(n):
    if n==1 or n==0:return 1
    return n*factoriL(n-1)
print(factoriL(5))

# 19. Write a function to remove all punctuation from a string.
import string  # for string.punctuation

def remove_punctuation(text):
    result = ""
    for char in text:
        if char not in string.punctuation:
            result += char
    return result

# Example
my_text = "Hello, world! Welcome to Python."
clean_text = remove_punctuation(my_text)
print(clean_text)

# 20. Write a function to capitalize the first letter of each word in a string. 
def capitalize_words(text):
    return text.title()

# Example
my_text = "hello world! welcome to python."
print(capitalize_words(my_text))

# approach2
def capitalize_words(text):
    words = text.split()               # split into list of words
    capitalized_words = [word.capitalize() for word in words]  # capitalize each word
    return " ".join(capitalized_words)  # join back into a string

# Example
my_text = "hello world! welcome to python."
print(capitalize_words(my_text))



# 21. Create a list comprehension to get squares of all even numbers in a range. 
list=[x*x for x in range(1,21)if x%2==0]
print(list)
# 22. Write a function to check if a string is an anagram. 
str1="baba"
str2="bbaa"
a=sorted(str1)
b=sorted(str2)
print(a==b)
# 23. Create a nested dictionary to represent student records.
stud={
    1:{
        "name":"bt",
        "roll":123  
    }, 
    2:{
        "name":"st",
        "roll":122  
    }
} 
print(stud)
# 24. Write a function to flatten a nested list. 
def flatend(nested):
    flat=[]

    for i in nested:
        if isinstance(i,list):
            flat.extend(flatend(i))
        else:
            flat.append(i)    
    
    return flat   
    
nested = [1, [2, [3, 4], 5], [6, 7], 8]
print(flatend(nested))     
