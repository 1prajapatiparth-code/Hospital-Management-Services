str1=input("ENTER YOUR EQUATION")
lst=[]
for x in str1.split(" "):
    lst.append(x)

print(lst)
lst1=[]
dic={"one":1,"two":2,"three":3,"plus":"+","mul":"*"}
for i in dic:
    for j in lst:
        if(i==j):
            lst1.append(dic[i])
print(lst1)
if(lst1[2]=='+'):
    print(lst1[0]+lst1[1])

if(lst1[2]=='*'):
    print(lst1[0]*lst1[1])
