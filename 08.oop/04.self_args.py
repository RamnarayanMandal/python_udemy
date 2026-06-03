class Chaicup :
    size = 150 #ml

    def describe(self) :
       return f" A {self.size} ml cup of chai"

cup = Chaicup()
print(cup.describe())  # Output: A 150 ml cup of chai
print(Chaicup.describe(cup))  # Output: A 150 ml cup of chai

cupTwo = Chaicup()
cupTwo.size = 200
print(cupTwo.describe())  # Output: A 200 ml cup of chai
print(Chaicup.describe(cupTwo))  # Output: A 200 ml cup of chai

