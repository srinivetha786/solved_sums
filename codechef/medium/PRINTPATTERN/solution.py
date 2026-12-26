# cook your dish here
t=int(input())
n=int(input())
for i in range(1,t+1):
    for j in range(1,n+1):
       print(" ".join([str(j)]*j))