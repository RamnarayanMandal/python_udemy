class ChaiOrder:
    def __init__(self,tea_type,sweetness,size):
        self.tea_type = tea_type,
        self.sweetness = sweetness,
        self.size = size
        

    @classmethod
    def conveted_dict(cls,orderData):
        return cls(
            orderData["tea_type"],
            orderData["sweetness"],
            orderData["size"],
        )
    
    @classmethod
    def conveted_str(cls,orderdata):
        tea_type,sweetness,size = orderdata.split("-")
        return cls(tea_type,sweetness,size)
    

obj1 = ChaiOrder.conveted_dict({"tea_type":"masala","sweetness":"meduim", "size":"large"})

obj2 = ChaiOrder.conveted_str("ginger-low-small")

obj3 = ChaiOrder("large","low","large")

print(obj1.__dict__)
print(obj2.__dict__)
print(obj3.__dict__)
