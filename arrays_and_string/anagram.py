
#check word==word(scrambled) | word frequency also count

def main():
    count=0
    inp=input("Enter input-word :: ")
    check_inp=input("Enter anagram :: ")
    dict={}
    check_dict={}
    for i in range(len(inp)):
        for j in range(len(inp)):
            if inp[i]==inp[j] and i!=j:
                count+=1 
        
        dict[inp[i]]=count
        count=0


    print(dict)

    if len(inp)==len(check_inp):
        for i in range(len(check_inp)):
            for j in range(len(check_inp)):
                if check_inp[i]==check_inp[j] and i!=j:
                    count+=1
            check_dict[check_inp[i]]=count
            count=0

    print(check_dict)

    same=d=dict==check_dict
    if same:
        print("Its a anagram")
    else:
        print("Its not")
    

if __name__=="__main__":
    main()