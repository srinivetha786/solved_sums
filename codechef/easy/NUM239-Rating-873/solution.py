# cook your dish here
t=int(input())
for i in range(t): 
    l,r=map(int,input().split())
    count=0

    for i in range(l,r+1):
        temp=i%10
        if temp in (2,3,9):
            count=count+1
    print(count)    