
#reverse order


def main():
    arr=[]
    res=[]
    inp=int(input("Enter number of inputs :: "))

    for _ in range(inp):
        num=int(input("Enter inputs:: "))
        arr.append(num)

    for i in range(len(arr)-1,-1,-1):
        print(f"{arr[i]}")
        res.append(arr[i])
        


    print(res)

if __name__=="__main__":
    main()