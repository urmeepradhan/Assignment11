def count(n):
    temp=n
    c=0
    while(temp!=0):
        temp=int(temp/10)
        c=c+1
    return c

def main():
    w=int(input("Enter number"))
    ans=count(w)
    print("Number of digits are",ans)

if __name__=="__main__":
    main()
