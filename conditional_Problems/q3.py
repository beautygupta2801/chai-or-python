YourScore=int(input("eneter your score:"))
if YourScore<0 or YourScore>100:
    print("recheck ur score")
    exit()
if YourScore<60:
    print('F')
elif YourScore<70:
    print('D')
elif YourScore<80: 
    print('C')
elif YourScore<90:
    print('B')
else: print('A')           