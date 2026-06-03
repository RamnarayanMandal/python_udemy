class ChaiOrder:
    def __init__(self, flavor, size):
        self.flavor = flavor
        self.size = size

    def describe(self):
        return f"A {self.size} ml cup of {self.flavor} chai"
    

order = ChaiOrder("masala", 150)
print(order.describe())  # Output: A 150 ml cup of masala chai

orderTwo = ChaiOrder("ginger", 200)
print(orderTwo.describe())  # Output: A 200 ml cup of ginger chai