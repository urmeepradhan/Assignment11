def reversal(n):
    temp=n
    c=0
    
    while(temp!=0):
        r=temp%10
        c=c*10+r

        temp=temp//10
        
    return c

def main():
    w=int(input("Enter number"))
    ans=reversal(w)
    print("Reversal of digits are",ans)

if __name__=="__main__":
    main()