#recursive power =2^4=16


def power(base,expo):
    if expo==0:
        return 1
    return base*power(base,expo-1)

def main():
    base=int(input("Enter base :: "))
    expo=int(input("Enter expo ::"))
    print(power(base,expo))

if __name__=="__main__":
    main()