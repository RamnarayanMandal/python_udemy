class Chai:
    def __init__(self,type_,strength):
        self.type_ = type_
        self.strength = strength

class ChaiShop:
    def __init__(self,type_,strength,spice_level):
        self.chai = Chai(type_,strength)
        self.spice_level = spice_level
    

class FancyChaiShop(ChaiShop):
    def __init__(self,type_,strength,spice_level,flavor):
        super().__init__(type_,strength,spice_level)
        self.flavor = flavor