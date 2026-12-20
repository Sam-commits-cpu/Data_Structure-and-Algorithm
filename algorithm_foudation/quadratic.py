#print every combination of an array

def main():
    n=int(input("Enter number of inputs ::"))
    num=[]

    for i in range(n):
        inp=int(input("Enter input :: "))
        num.append(inp)

    #combinations
    for j in range(1,len(num)+1):
        for k in range(1,len(num)+1):
            print(f"[ {j} {k} ]")

if __name__=="__main__":
    main()