'''5. Applying a 20% discount to all items in a shopping cart:
price = [100, 50, 200, 75] implement using lambda function'''

price = [100, 50, 200, 75]

discounted_price= list(map(lambda x: x - (0.2*x) ,price))
print(discounted_price)