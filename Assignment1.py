# 1 #  Write a Program to calculate the percentage of student based on marks of any 5 students.
# Input for user
m1 = int(input("enter mark of sub 1:"))
m2 = int(input("enter mark of sub 2:"))
m3 = int(input("enter mark of sub 3:"))
m4 = int(input("enter mark of sub 4:"))
m5 = int(input("enter mark of sub 5:"))

# Calculate the total marks and percentage
gain_marks = m1 + m2 + m3 + m4 + m5
percentage = (gain_marks / 500) * 100
print(f'Precentage is {percentage}%.')

2 #  Write a program to calculate area of rectangle based on length and breadth in Python.
 # Input length and breadth from the user
length = float(input("Enter the length of the rectangle: "))
breadth = float(input("Enter the breadth of the rectangle: "))

# Calculate area
area = length * breadth

# Display the result
print(f"The area of the rectangle is: {area:.2f}")


3 # Program to find quotient and remainder

# Input from the user
numerator = int(input("Enter the numerator: "))
denominator = int(input("Enter the denominator: "))

# Check if the denominator is not zero
if denominator != 0:
    quotient = numerator // denominator
    remainder = numerator % denominator

    print(f"Quotient: {quotient}")
    print(f"Remainder: {remainder}")
else:
    print("Error: Division by zero is not allowed.")

4 # Program to calculate simple interest

# Input from the user
P = float(input("Enter the principal amount (P): "))
T = float(input("Enter the time in years (T): "))
R = float(input("Enter the rate of interest (R): "))

# Calculate simple interest
SI = (P * T * R) / 100

# Display the result
print(f"Simple Interest = {SI}")

5 # Program to calculate compound interest

# Input from the user
P = float(input("Enter the principal amount (P): "))
T = float(input("Enter the time in years (T): "))
R = float(input("Enter the rate of interest (R): "))

# Calculate compound amount
A = P * (1 + R / 100) ** T

# Calculate compound interest
CI = A - P

# Display the result
print(f"Compound Interest = {CI}")

6 # Program to find the third angle of a triangle

# Input two angles from the user
angle1 = float(input("Enter the first angle: "))
angle2 = float(input("Enter the second angle: "))

# Check if the sum of the two angles is less than 180
if angle1 + angle2 < 180:
    angle3 = 180 - (angle1 + angle2)
    print(f"The third angle is: {angle3} degrees")
else:
    print("Invalid angles. The sum of two angles must be less than 180.")

7 import cmath  # Use cmath to handle complex roots

# Input coefficients from the user
a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))

# Calculate the discriminant
D = (b**2) - (4*a*c)

# Calculate the two roots
root1 = (-b + cmath.sqrt(D)) / (2 * a)
root2 = (-b - cmath.sqrt(D)) / (2 * a)

# Display the results
print(f"The roots of the equation are: {root1} and {root2}")

8 # Write the program to convert days into year,weeks and days
# input from user
days = int(input("enter days:"))
# calculate the yaers,weeks, days
years = days // 365

days = days % 365
weeks = days // 7
days = days % 7
# Display the result
print(f'{years}years {weeks}weeks {days}days')

9 # Write aProgram to enter base and height of a tringle find the area 

# Input base and height from the user
base = float(input("Enter the base of the triangle: "))
height = float(input("Enter the height of the triangle: "))

# Calculate area
area = 1/2 * base * height

# Display the result
print(f"The area of the triangle is: {area}")

10 # Write the program to calculate area of an equilateral triangle.
import math  

# Input the length of a side from the user
side = float(input("Enter the length of the side of the equilateral triangle: "))

# Calculate the area
area = (math.sqrt(3) / 4) * (side ** 2)

# Display the result
print(f"The area of the equilateral triangle is: {area}")

11 #Find the area of circumference of circle
import math

# Input radius from the user
radius = float(input("Enter the radius of the circle: "))

# Calculate area and circumference
area = math.pi * radius ** 2
circumference = 2 * math.pi * radius

# Display the results
print(f"Area of the circle = {area:.2f}")
print(f"Circumference of the circle = {circumference:.2f}")

12 #Find the volume of sphere
import math

# Input radius from the user
radius = float(input("Enter the radius of the sphere: "))

# Calculate volume
volume = (4/3) * math.pi * radius ** 3

# Display the result
print(f"Volume of the sphere = {volume:.2f}")







