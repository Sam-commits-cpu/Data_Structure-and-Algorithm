#cal factorial of n

def fact(n):

    if n==0:
        return 1

    return n*fact(n-1)

def main():
    inp=int(input("Enter input:: "))
    res=fact(inp)

    print(res)

if __name__=="__main__":
    main()