class Chai:
    origin = 'India'

print(Chai.origin)  # Output: India
Chai.is_hot = True
print(Chai.is_hot)  # Output: True

masala = Chai()

print(masala.origin)  # Output: India
print(masala.is_hot)  # Output: True
masala.is_hot = False
print(f"masala.is_hot: {masala.is_hot}")  # Output: False
print(f"Chai.is_hot: {Chai.is_hot}")  # Output: True