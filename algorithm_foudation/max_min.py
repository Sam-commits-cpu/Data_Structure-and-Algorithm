
#find max and min in a arr

def main():
    arr=[]
    c=0
    d=0
    min=-999
    max=999
    inp=int(input("Enter Number of inputs ::"))
    for _ in range(inp):
        num=int(input("Enter Number :: "))
        arr.append(num)

    #min and max
    for i in range(len(arr)):
        for j in range(len(arr)):
            if arr[i]<=arr[j]:
                c+=1
                if c==len(arr):
                    min=arr[i]
                    print(f"min {min}")
                    break
            else:
                c=0

    for i in range(len(arr)):
            for j in range(len(arr)):
                if arr[i]>=arr[j]:
                    d+=1
                    if d==len(arr):
                        max=arr[i]
                        print(f"max {max}")
                        break
                else:
                    d=0



if __name__=="__main__":
    main()