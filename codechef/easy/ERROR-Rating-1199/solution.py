# cook your dish here
t=int(input())
while t>0:
    num=input()
   
    x="010"
    y="101"

    if x in num or y in num:
        print("Good")
    else:
        print("Bad")
            
    t-=1        