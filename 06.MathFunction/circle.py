import math

input_radius = float(input("Enter the radius of the circle: "))

area = math.pi * input_radius**2
circumference = 2 * math.pi * input_radius

print(f"Area of the circle: {round(area, 2)}")
print(f"Circumference of the circle: {round(circumference, 2)}")