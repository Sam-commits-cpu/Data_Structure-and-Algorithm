# Operation	Array
# Initial	[1, 2, 3, 4, 5, 6, 7]
# Reverse all	[7, 6, 5, 4, 3, 2, 1]
# Reverse first 3	[5, 6, 7, 4, 3, 2, 1]
# Reverse remaining	[5, 6, 7, 1, 2, 3, 4]



def main():
    arr=[]
    inp=int(input("Enter No. of inputs :: "))

    for _ in range(inp):
        x=int(input("Enter Inputs:: "))
        arr.append(x)

    reverse=int(input("Enter number of elements to be reversed :: "))
    print(arr)


    for i in range(len(arr)):
        for j in range(i,len(arr)):
            if arr[i]<arr[j]:
                temp=arr[j]
                arr[j]=arr[i]
                arr[i]=temp
            
                
    print(arr)

    for k in range(len(arr)):
        for l in range(k,reverse):
            if arr[k]>arr[l]:
                temp=arr[l]
                arr[l]=arr[k]
                arr[k]=temp

    print(arr)


if __name__=="__main__":
    main()