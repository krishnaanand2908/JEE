import numpy as np
import matplotlib.pyplot as plt

# -------- PARAMETERS --------
N = 10_000_000
a = 0.01        # MUCH smaller spacing → high density
R = 10

# -------- GENERATE CRYSTAL (VECTORISED) --------
# Create a dense grid
x_vals = np.arange(-R, R, a)
y_vals = np.arange(-R, R, a)

X, Y = np.meshgrid(x_vals, y_vals)

# Flatten
X = X.ravel()
Y = Y.ravel()

# Keep only points inside circle
mask = X**2 + Y**2 <= R**2
x = X[mask]
y = Y[mask]

# If too many points, randomly sample EXACTLY N
if len(x) > N:
    idx = np.random.choice(len(x), N, replace=False)
    x = x[idx]
    y = y[idx]

# -------- ISOTROPY CHECK --------
angles = np.linspace(0, np.pi, 180)
counts = []
tolerance = 0.05

for theta in angles:
    A = np.sin(theta)
    B = -np.cos(theta)
    
    dist = np.abs(A * x + B * y)
    count = np.sum(dist < tolerance)
    counts.append(count / len(x))

# -------- PLOTS --------
plt.figure(figsize=(6,6))
plt.scatter(x, y, s=0.1)  # very small size for dense plot
plt.title("Crystalline Structure (Dense Circular)")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid()

plt.figure()
plt.plot(np.degrees(angles), counts)
plt.xlabel("Angle (degrees)")
plt.ylabel("Normalized count")
plt.title("Anisotropy Check (Crystalline - High Density)")
plt.grid()

plt.show()