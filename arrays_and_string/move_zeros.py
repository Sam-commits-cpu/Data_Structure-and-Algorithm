# Given an integer array nums, return True if any value appears at least twice in the array. Return False if every element is unique.

# [0,1,0,2,3]
# [1,2,3,0,0]


def main():
    countx=0
    arr=[]
    count=0
    inp=int(input("Enter No. of inputs:: "))

    for _ in range(inp):
        x=int(input("Enter input :: "))
        arr.append(x)

    print(arr)

    for j in range(len(arr)):
        if arr[j]==0:
            count+=1

    while True:
        if countx==count:
            print(arr)
            break
        for i in range(len(arr)):
                if arr[i]==0:
                    if i+1==len(arr):
                        break
                    else:
                        temp=arr[i]
                        arr[i]=arr[i+1]
                        arr[i+1]=temp
        countx+=1

    
    

if __name__=="__main__":
    main()

    