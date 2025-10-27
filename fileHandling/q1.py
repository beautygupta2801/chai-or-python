'''f=open("practice.txt",'w')
f.write("hii everone \n we are learning File I/O \n using JAVA. \n i like programming in JAVA")

f.close()'''

'''f=open("practice.txt",'r')
data=f.read()
print(data)
new_data=data.replace("JAVA","Python")
print(new_data)


f=open("practice.txt",'w')
f.write(new_data)

f.close()'''



# check learing exist or not
'''f=open("practice.txt",'r')
data=f.read()
print(data)
word="learning"
if data.find(word)!=-1:
    print("found")
else:print("not found") '''


# q2---
word="learning"
f=open("practice.txt",'r')
lineno=1
while f:
    line=f.readline()
    print(line)

    if line.find(word)!=-1:
        print("found",lineno)
        break
    lineno+=1




