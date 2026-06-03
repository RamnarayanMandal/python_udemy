class BaseChai:

    def __init__(self ,type_):
        self.type_ = type_
   
    def preapre(self):
        return f"Preparing a {self.type_} chai...."
    
class MasalaChai(BaseChai):

    def add_spices(self):
        return "Adding spices to the chai...."
    
class ChaiShop:
    chai_cls = BaseChai

    def __init__(self):
        self.chai = self.chai_cls("ginger")
    
    def serve_chai(self):
        print(f"Serving a {self.chai.type_} chai in the shop....")
        self.chai.preapre()

class FancyChaiShop(ChaiShop):
    chai_cls = MasalaChai

    def serve_chai(self):
        print(f"Serving a {self.chai.type_} chai in the fancy shop....")
        self.chai.preapre()
        self.chai.add_spices()

shop = ChaiShop()
shop.serve_chai()

fancy_shop = FancyChaiShop()
fancy_shop.serve_chai()
