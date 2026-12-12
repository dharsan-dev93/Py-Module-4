# Classes and Objects in Python: Calculate the Area of a Circle

## 🎯 Aim
To calculate the area of a circle using a class named cse and a method named mech.

## 🧠 Algorithm
1. Get the radius from the user.
2. Define class cse and method mech().
3. Calculate the area using pi * radius ** 2.
4. Create an object and call the method.

## 🧾 Program

~~~python
import math

class cse:
    def mech(self, radius):
        area = math.pi * radius ** 2
        print("Area of the circle:", round(area, 2))

radius = float(input("Enter the radius: "))
obj = cse()
obj.mech(radius)
~~~

![Python program screenshot](images/area_of_circle_program.png)

## Output

~~~text
Enter the radius: 5
Area of the circle: 78.54
~~~

![Program output screenshot](images/area_of_circle_output.png)

## Result
The program successfully calculates the area of a circle using a class and object.
