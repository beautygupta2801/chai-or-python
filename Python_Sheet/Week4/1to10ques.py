# Q1. Write a Python program to check if a string has all unique characters. 
'''def has_all_unique_characters(str):
    seen=set()
    for char in str:
        if char  in seen:
            return False
        seen.add(char)
    return True
print(has_all_unique_characters("bbtk"))'''
# Example


# Q2. Create a program that removes all duplicate characters from a string. 

  
# Q3. Write a script to count the frequency of each character in a string. 
'''def count_freq_of_char(str):
    freq={}
    for char in str:
        freq[char]=freq.get(char,0)+1
        
    for ch,fr in freq.items():
        print(f"{ch} occur {fr} times")    
count_freq_of_char("hello")
# Q4. Write a program that accepts a sentence and calculates the number of upper and lower case letters.
def count_uppercase_lowercase_char(sentence):
    no_of_uppercase=0
    no_of_lowercase=0
    for ch in sentence:
        ascii=ord(ch)
        if ascii>64 and ascii<91:
            no_of_uppercase+=1
        elif  ascii>96 and ascii<123:   
            no_of_lowercase+=1
    
    print(f"no_of_lowercase letter:{no_of_uppercase}") 
    print(f"no_of_lowercase letter:{no_of_lowercase}")       

print(count_uppercase_lowercase_char("HII i m Beauty") )'''
     
# Q5. Create a program to find the longest word in a sentence. 
'''sentence="hi i m beauty a engineering student"
sentence_arr=sentence.split()
longestword=""
maxlen=0
for word in sentence_arr:
    if(len(word)>maxlen):
        maxlen=len(word)
        longestword=word
        
print(longestword)     '''   
    
# Q6. Write a program that takes a string and returns the string in reverse order without using [::-1]. 
'''str="beauty"
reverseStr=""
for i in str:
    reverseStr=i+reverseStr
print(reverseStr)    
    
# Q7. Create a Python function to check if a string is a pangram. 
def check_pangram(sentence):
    letter_in_sentence=set(ch.lower() for ch in sentence if ch.isalpha())
    if len(letter_in_sentence)==26:
        return True
    else: False
    
if check_pangram("The quick brown fox jumps over the lazy dog"):print("yes its pangram")
else:print("No not pangram")'''
        
    

# Q8. Write a Python script to sort words in a sentence alphabetically. 
'''sentence="hi i m beauty a engineering student"
sentence_arr=sentence.split()
sentence_arr.sort()
print(sentence_arr)'''
# Q9. Write a program to check if two strings are anagrams. 

# Q11. Create a program that extracts numbers from a string and returns their sum. 
'''sentence ="i m 45 yrs old"
ans=0
for i in sentence:
    if ord(i)>=48 and ord(i)<58:
        num=int(i)
        ans+=num
        
print(ans) '''       
        
        
# Q12. Write a program to replace all spaces in a string with underscores. 
'''sentence="hi i m beauty a engineering student"
sentence_arr=sentence.split()
result='_'.join(sentence_arr)
print(result)'''
# Q13. Write a function to count how many times a substring appears in a string. 
'''cnt_of_a_substr=0
sentence="aab bbaaab"
check="aab"
for i in range(len(sentence)-len(check)+1):
    if(sentence[i:i+len(check)]==check):
        cnt_of_a_substr+=1
 
print(cnt_of_a_substr)'''    
            
        

# Q14. Write a script to convert a string into title case without using .title(). 
'''
strr="hii i  beauty"
strr=strr.lower()
newstrr=strr.split()
title_words=[]
for word in newstrr:
    new_word=chr(ord(word[0])-32)+word[1:]
    title_words.append(new_word)
    
ans=' '.join(title_words) 
print(ans)   '''
# Q15. Write a Python program to merge two dictionaries into one. 
'''dict1={
    "name":"bt",
    "roll":29
}
dict2={
    "dob":21,
    "mob":5225
}
print(dict1 | dict2)
dict1.update(dict2)
print(dict1)'''
# Q16. Create a program to filter out all non-alphabetic characters from a string.
'''str1="hii i %$  beaut&&y"
ans=""
for ch in str1:
    if ch.isalpha():
        ans+=ch
    elif ch==" ":
        ans+=ch 
        
print(ans)   '''        
# Q17. Write a function that returns True if a string ends with a given suffix. 
suff="bba"
str1="bbaaab bba"
str2="aab"
if(len(str2)<len(suff)):print("no") 
elif str2[-len(suff):]==suff:
    print("yes")
else:print("no")    


# Q18. Create a program that counts words, characters, and lines in a paragraph. 
para="sejcksjushdkkishemslju kjcilulas jdiojim kqwjidmm "
count_words=0
count_char=0
count_lines=0

# Q19. Write a script to encode a string using Caesar cipher (shift = 3). 
# Q20. Write a program that accepts a string and counts vowels and consonants. 
# Q21. Create a script to convert binary string to decimal. 
# Q22. Write a program to count the number of words starting with a vowel in a string. 
# Q23. Create a script that takes a sentence and removes all stop words. 
# Q24. Write a Python program to split a sentence into words and reverse each word.