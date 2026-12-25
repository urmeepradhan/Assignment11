def sum(n):
    temp=n
    c=0
    
    while(temp!=0):
        r=temp%10
        c=c+r

        temp=temp//10
        
    return c

def main():
    w=int(input("Enter number"))
    ans=sum(w)
    print("Sum of digits are",ans)

if __name__=="__main__":
    main()