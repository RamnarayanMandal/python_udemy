class Sample:
    def __init__(self,age):
        self._age = age

    @property
    def getAge(self):
        return self._age +10
    
    @getAge.setter
    def getAge(self,age):
        if 1<=age <=10:
            self._age = age

        else:
            raise ValueError("age must between 1 to 10")
        
obj = Sample(0)
print(obj.getAge)


