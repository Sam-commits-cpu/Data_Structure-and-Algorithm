#res all duplicate elements

def main():
    arr=[]
    c=0
    duplicates=[]
    inp=int(input("Enter number of inputs ::"))

    for _ in range(inp):
        num=int(input("Enter number ::"))
        arr.append(num)

    for j in range(len(arr)):
        for k in range(len(arr)):
            if k!=j and arr[j]==arr[k]:
                c+=1
                if arr[j] not in duplicates and c>1:
                    duplicates.append(arr[j])

            

    print(duplicates)

if __name__=="__main__":
    main()