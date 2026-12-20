#sum using recursion

def summ(arr,n):
    if n==0:
        return arr[0]
    return arr[n] + summ(arr,n-1)

def main():
    arr=[10,20,30,40,50]
    print(summ(arr,len(arr)-1))

if __name__=="__main__":
    main()
    