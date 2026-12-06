#create a class(2 D ventor) and use it to create another class representing 3D vector.

class Vector2D:
    def __init__(self,i,j):
        self.i=i
        self.j=j
        
    def show(self):
        print(f"the vector is {self.i}i + {self.j}j")        
        
class Vector3D(Vector2D):
    def __init__(self,i,j,k):
        super().__init__(i,j) #keyword
        self.k=k
    def show(self):
        print(f"the vector is {self.i}i + {self.j}j+{self.k}k")    
    
a= Vector2D(1,2)
a.show()
b= Vector3D(1,2,3)    
b.show()