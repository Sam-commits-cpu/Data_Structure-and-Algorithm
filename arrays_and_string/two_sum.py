# Problem:

# Given an array of integers and a target value, find the indexes of two numbers whose sum equals the target.

#[1,2,3,4,5]
#index=[0,2]=4

def main():
    x=[1,2,3,4,5]
    indexies=[]
    target=int(input("Enter number ::"))

    for i in range(len(x)):
        for j in range(len(x)):
            if i!=j and i<j:
                if x[i] + x[j] == target:
                    indexies.append(i)
                    indexies.append(j)
                    break

    print(indexies[0],indexies[1])
    
if __name__=="__main__":
    main()

