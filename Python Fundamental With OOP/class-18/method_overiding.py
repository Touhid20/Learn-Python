class Shape:
    def __init__(self, length, width):
        self.length = length
        self.width = width
        print(self.length, self.width)

    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, length, width):
    #         self.length = length
    #         self.width = width
        super().__init__(length, width)
    # print("Rectangle:", self.length, self.width)

    def area(self):
            return self.length * self.width   

class Circle(Shape):
    def __init__(self, radius):
                self.radius = radius
                print("Circle:", self.radius)
    def area(self):
        return self.radius**2 * 3.1416 

r = Rectangle(10, 20)
print(r.area())

c = Circle(10)
print(c.area())


#  Assignment use case of supper function
# multiple inheritance er khetre supper function kibabe kaj korbe


        