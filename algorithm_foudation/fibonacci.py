#generate fibonacci series = sum of last to numbers 0,1,1,2,3,5,8,13,21

def fibo(n):
    if n<=1:
        return n 

    return fibo(n-1) + fibo(n-2)

def main():
    inp=int(input("Enter number of fibo series :: "))

    for i in range(inp):
        print(fibo(i),end=" ")
    


if __name__=="__main__":
    main()