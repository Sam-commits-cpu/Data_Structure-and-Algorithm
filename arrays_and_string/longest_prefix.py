#["flower","flow","flight"]
#res="fl"


def main():
    x=int(input("Enter No.of Inputs:: "))
    arr=[]
    temp=""
    word=""


    for _ in range(x):
        inp=input("Enter Word :: ")
        arr.append(inp)

    for i in range(len(arr)):
        for j in range(len(arr)):
            if len(arr[i])<len(arr[j]):
                temp=arr[j]
                arr[j]=arr[i]
                arr[i]=temp


    print(arr)

    for i in range(len(arr),0,-1):
        for j in range(1,len(arr)):
            if arr[0][:i] in arr[j]:
                continue
            else:
                word=arr[0][:i-1]
                break
    if len(arr)==1:
        print(arr[0])
    else:
        print(word)

if __name__=="__main__":
    main()
