import numpy as np
import os

os.system('cls' if os.name == 'nt' else 'clear')
stop = False

while not stop:
    tan_x = input("Enter the value of tan(x) -> ")
    # in degrees
    try:
        print(f"for tan(x) = {tan_x}, x = {np.arctan(float(eval(tan_x)))*180/3.14} degrees")
    except:
        stop = True