daily_sale = [
    5,42,12,2,3,86,74,100
]

# find the total sale for the day above 10 

total_sale = sum(sale for sale in daily_sale if sale > 10)
print(total_sale)