import math

class cse:
    def mech(self, radius):
        area = math.pi * radius ** 2
        print("Area of the circle:", round(area, 2))

radius = float(input("Enter the radius: "))
obj = cse()
obj.mech(radius)
