import numpy as np
import matplotlib.pyplot as plt

# Step 1: Generate random points (amorphous structure)
N = 10_000_000  # even 1M is enough
r = 10 * np.sqrt(np.random.rand(N))
theta_rand = 2 * np.pi * np.random.rand(N)

x = r * np.cos(theta_rand)
y = r * np.sin(theta_rand)

# Step 2: Define angles (directions)
angles = np.linspace(0, np.pi, 180)  # 0 to 180 degrees
counts = []

# Thickness tolerance (how close a point must be to a line)
tolerance = 0.01 # smaller tolerance for amorphous structure

# Step 3: Count particles near each line
for theta in angles:
    # Line: y = (tan(theta))x → convert to general form Ax + By = 0
    A = np.sin(theta)
    B = -np.cos(theta)
    
    # Distance of each point from line
    dist = np.abs(A * x + B * y)
    
    # Count points close to line
    count = np.sum(dist < tolerance)
    counts.append(count)

# Step 4: Plot random points
plt.figure(figsize=(6,6))
plt.scatter(x, y, s=5)
plt.title("Random Amorphous Structure")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid()

# Step 5: Plot isotropy check
plt.figure()
plt.plot(np.degrees(angles), counts)
plt.xlabel("Angle (degrees)")
plt.ylabel("Number of particles near line")
plt.title("Isotropy Check (Should be roughly flat)")
plt.grid()

plt.show()