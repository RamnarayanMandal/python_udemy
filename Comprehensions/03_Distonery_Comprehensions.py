tea_prices_inr ={
    "masala chai": 30,
    "green tea": 25,
    "lemon tea": 20,
    "ginger tea": 35,
}

tea_prices_used = { tea: price/80 for tea, price in tea_prices_inr.items()  }

print(tea_prices_used)