f=open("practice.txt",'r')
data=f.read()
print(data)
new_data=data.replace("JAVA","Python")
print(new_data)


f=open("practice.txt",'w')
f.write(new_data)

f.close()