from pydantic import BaseModel
from typing import List,Dict,Optional

class Cart(BaseModel):
    user_id:int
    items:List[str]
    quantities:Dict[str,int]


class BlagPost(BaseModel):
    title:str
    content:str
    image_url:Optional[str]=None

cart_data = {
    "user_id":123,
    "items":["laptop","mouse","keybord"],
    "quantities":{"laptop":1,"mouse":12,"kaybord":10}
}

cart = Cart(**cart_data)

print(cart)
print(cart.items)