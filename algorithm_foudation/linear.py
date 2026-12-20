
#cal total 
def main():
    num=[]
    res=0
    n=int(input("Enter number of inputs:: "))

    for i in range(n):
        inp=int(input("Enter input:: "))
        num.append(inp)

    for j in range(len(num)):
        res+=num[j]

    print("result :: ",res)

if __name__=="__main__":
    main()    