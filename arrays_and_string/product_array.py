#every product except self 

def main():
    inp=int(input("Enter No.of Inputs ::"))
    arr=[]
    res=[]
    mul=1
    for _ in range(inp):
        x=int(input("Input :: "))
        arr.append(x)

    for i in range(len(arr)):
        for j in range(len(arr)):
            if i!=j:
                mul*=arr[j]
        res.append(mul)
        mul=1

    print(res)

if __name__=="__main__":
    main()


    
