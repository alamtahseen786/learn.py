# create a class 'pets'from a class 'animal'and further create a class 'dog' from the class 'pets'.Add a method 'bark'to class'dog'

class animal():
    pass
class pets(animal):
    pass
class dog(pets):
    @staticmethod
    def bark():
        print("bow bow")
        
d=dog()
d.bark()