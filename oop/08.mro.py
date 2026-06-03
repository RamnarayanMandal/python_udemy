class A:
    def method(self):
        return "Method from class A"

class B(A):
    def method(self):
        return "Method from class B"

class C(A):
    def method(self):
        return "Method from class C"

class D(B, C): # Method Resolution Order (MRO) determines which method is called when there are multiple inheritance paths. In this case, class D inherits from both B and C, and since B is listed before C in the inheritance list, the method from class B will be called when we invoke the method on an instance of class D.
    pass

cup = D()
print(cup.method())  # Output: Method from class B