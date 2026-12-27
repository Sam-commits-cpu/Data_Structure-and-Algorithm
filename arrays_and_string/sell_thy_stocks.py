# Problem:

# You are given an array representing the stock price on different days.

# You must:
# - Buy the stock on one day.
# - Sell it on a later day.
# - Calculate the maximum possible profit.

#look for the day to buy the stock at lowest and sell it at maximum price
#res is max-profit
#get first as reference min , compare that to every other element , set max diff in profit as min and max
#2,1,3,5

def main():
    ref=0
    count=0
    stock_list=[]
    max_diff_stock=[]
    stock=[]
    diff_stocks=[]
    min=0
    max=999
    inp=int(input("Enter number of days ::"))
    for i in range(inp):
        stockprice=int(input(f"Enter stock price for the day {i} ::"))
        stock.append(stockprice)

    for j in range(len(stock)):
        ref=stock[j]
        for k in range(j,len(stock)):
            if stock[k]-ref<=0:
                continue
            else:
                stock_list.append(stock[k]-ref)
            
            max_diff_stock+=stock_list
        stock_list=[]


    print(stock)
    print(max_diff_stock)

    for a in range(len(max_diff_stock)):
        for b in range(len(max_diff_stock)):
            if max_diff_stock[a]>=max_diff_stock[b]:
                count+=1
                if count==len(max_diff_stock):
                    max=max_diff_stock[a]
                    
                    break
            else:
                count=0

    print(f"max profit {max}")

                 
if __name__=="__main__":
     main()