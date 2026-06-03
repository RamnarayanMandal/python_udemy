favourite_chais = [
    "masala chai",
    "green tea",
    "masala chai",
    "Lemon tea",
    "Green tea",
    "Iced Lemon Tea"
    "chocolate chai",
    "masala chai",
]

unique_chai = {chai for chai in favourite_chais}
print(unique_chai)

count_each_chai = {chai: favourite_chais.count(chai) for chai in favourite_chais if favourite_chais.count(chai) }
print(count_each_chai)



recipes = {
    "masala chai":["ginger","cardamom", "clove", "cinnamon"],
    "Elaichi chai ":["cardamom","milk"],
    "Spicy Chai":["ginger","black pepper","cinnamon"],
}



unique_spices = {spice for ingredients in recipes.values() for spice in ingredients}
print(unique_spices)