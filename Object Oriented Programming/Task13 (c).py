class Rectangle :
    def __init__(self, length, width) :
        self.length = length
        self.width = width
    def calculate_area(self) :
        self.area = self.length * self.width
        return self.area
    def calculate_perimeter(self) :
        self.perimeter = 2 * (self.length + self.width)
        return self.perimeter
    def display_rectangle_info(self) :
        print("Length :", self.length)
        print("Width :", self.width)
        print("Area :", self.calculate_area())
        print("Perimeter :", self.calculate_perimeter())
        print("-" * 30)

rectangle1 = Rectangle(5, 10)
rectangle2 = Rectangle(7, 14)
print("--- Rectangle Information ---")
rectangle1.display_rectangle_info()
rectangle2.display_rectangle_info()