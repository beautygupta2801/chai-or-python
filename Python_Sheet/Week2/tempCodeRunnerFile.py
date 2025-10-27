l1=[1,2,3,4,5,6]
l2=[1,2,3,8,9]
l1.sort()
l2.sort()
ptr1=0
ptr2=0

ans=[]
for ele in l1:
    if ele in l2 and ele not in l1:
        ans.append(ele)
print(ans) 