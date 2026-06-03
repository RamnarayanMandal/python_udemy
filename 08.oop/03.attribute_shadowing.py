class Chai:
    temperature = 'hot'
    strength = 'strong'

cuttingchai = Chai()
print(cuttingchai.temperature)  # Output: hot

cuttingchai.temperature = 'cold'
print(cuttingchai.temperature)  # Output: cold

cuttingchai.cup = 'ceramic'
print(cuttingchai.cup)  # Output: ceramic

del cuttingchai.temperature
print(cuttingchai.temperature)  # Output: hot

del cuttingchai.cup
print(cuttingchai.cup)  # This will raise an AttributeError since 'cup' has been deleted from the instance.
