import math
def prime(i):
    t=math.sqrt(i)
    n=2
    count=0
    while(n< t):
       
        if i%n==0:
            count+=1
        n+=1    

    return count        


def main():
    x=int((input("Enter number :")))
    ans=prime(x)

    if ans>1:
        print("Not prime")
    else:
        print("Prime")    

if __name__=="__main__":
    main()    