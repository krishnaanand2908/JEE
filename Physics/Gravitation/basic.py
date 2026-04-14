import os

os.system('cls' if os.name == 'nt' else 'clear')

c: int = 299_792_458  # Speed of light in m/s

m1: float = float(input("Enter the mass of the first object (in kg): "))
m2: float = float(input("Enter the mass of the second object (in kg): "))
r: float = float(input("Enter the distance between the centers of the two objects (in meters): "))
G: float = 6.67430e-11  # Gravitational constant in m^3 kg^-1 s^-2

#! Calculate the gravitational force using Newton's law of universal gravitation

if r == 0:
    print("Distance between objects cannot be zero.")
elif r > c:
    print("Force between m1 and m2 in 1 second is zero.")
else:
    F: float = G * (m1 * m2) / (r ** 2)
    print(f"The gravitational force between the two objects is: {F} N")

