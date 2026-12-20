

#type 1
l1=[1,2,3,4,5]
for i in l1:
    print(i)

#type 2

for i in range(5):
    print('hello')

#type 3
prices=[30,55,60,39,50]

for i in range(5):
    print(prices[i])

prices=[30,55,60,39,50]
volumes=[100,200,300,400,500]

total_price_volume = 0
total_volume = 0

for i in range(len(prices)):
    total_price_volume += prices[i] * volumes[i]
    total_volume += volumes[i]

vwap = total_price_volume / total_volume
print("VWAP:", vwap)


stock_prices={"AAPL": 150, "GOOGL": 2500, "MSFT": 300,"AMZN": 3500, "TSLA": 700}
for i in stock_prices:
    print(i,stock_prices[i])

print(list(stock_prices.keys()))
print(list(stock_prices.values()))
print(list(stock_prices.items()))

for k,v in stock_prices.items():
    print(k,v)


fib = [0, 1]

for i in range(8):
    fib.append(fib[-1] + fib[-2])

print(fib)

