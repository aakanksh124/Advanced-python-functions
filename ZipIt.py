s1 = ['a','b','c']
s2 = [1,2,3]

s3 = list(zip(s1,s2))
print(s3)

x1 = [10,20,30,40]
y1 = [100,200,300,400]
for x,y in zip (x1,y1[::-1]):
    print(x,y)

stocks = ["reliance","TCS","Infosys"]
prices = [2145,3451,2999]

s = {stock:price for stock,price in zip(stocks,prices)}
print(s)