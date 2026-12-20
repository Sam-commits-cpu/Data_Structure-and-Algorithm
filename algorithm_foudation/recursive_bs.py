#recursive binary search
#arr target result=index


#arr=[1,2,3,4,5,6,7]
def binary_search(arr,target,start,end):

    if start>end:
        return -1

    mid=(start+end)//2
    print(f"mid-index {mid}")
    if arr[mid]==target:
        return mid
    elif target<arr[mid]:
        return binary_search(arr,target,start,mid-1)
    else:
        return binary_search(arr,target,mid+1,end)
    




def main():
    arr=[10,20,30,40,50,60,70,80,90,100,110,120]
    inp=int(input("Enter number to be searched :: "))
    res=binary_search(arr,inp,0,len(arr))
    if res!=-1:
        print(f"{inp} is found in the index [{res}]")
    else:
        print(f"{inp} not found")
if __name__=="__main__":
    main()