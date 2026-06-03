class ChaiUtils:
    
    @staticmethod
    def clean_ingredients(text):
       return [item.strip() for item in text.split(",")]
    
raw = "water   , water       , milk       ,honey"

# obj = ChaiUtils()

# print(obj.clean_ingredients(raw))

clean = ChaiUtils.clean_ingredients(raw)

print(clean)



