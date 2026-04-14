import random
from string import printable

with open("This file is quite harmless.txt", "a") as f:
    for i in range(10_000_000):
        f.write(printable[random.randint(0, len(printable) - 1)]*i)
        f.write("\n")
        
        