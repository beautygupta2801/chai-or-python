str="beauty"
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
else:print("No not pangram")