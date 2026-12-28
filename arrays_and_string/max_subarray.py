
#contiguous elements - subarray | contiguous subarray's sum shd be higher than others

def main():
    sum=0
    temp_arr=[]
    max=0
    d=0
    inp=int(input("Enter No. of inputs ::"))
    arr=[]
    for _ in range(inp):
        x=int(input("Enter input :: "))
        arr.append(x)

    for i in range(len(arr)):
        for j in range(i,len(arr)):
            sum+=arr[j]
        temp_arr.append(sum)
        sum=0

    print(arr)
    print(temp_arr)

    for i in range(len(temp_arr)):
                for j in range(len(temp_arr)):
                    if temp_arr[i]>=temp_arr[j]:
                        d+=1
                        if d==len(temp_arr):
                            max=temp_arr[i]
                            print(f"max {max}")
                            break
                    else:
                        d=0

    
if __name__=="__main__":
    main()
