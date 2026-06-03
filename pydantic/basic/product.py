from pydantic import BaseModel

class Product(BaseModel):
    id:int
    name:str
    price:float
    in_stock:bool = True

Product_one = Product(id=50,name="chai",price=50,in_stock=False)
product_two = Product(id=51,name="chai and biskit",price=55,in_stock=True)
product_three = Product(id=52,name="chai and malai",price=60)

print(Product_one)
print(product_two)
print(product_three)
