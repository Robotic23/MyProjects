import math
import matplotlib.pyplot as plt

u = 20
angle = 45 # in degrees
g = 9.8

angle = math.radians(angle)

u_x = u * math.cos(angle)
u_y = u * math.sin(angle)

# Total time
T = (2*u_y) / g

x_points = []
y_points = []

t = 0
dt = 0.2

while t<=T:
    S_y = (u_y*t) - (0.5*g*t**2)
    S_x = u_x*t

    x_points.append(S_x)
    y_points.append(S_y)

    t+=dt

plt.plot(x_points, y_points, marker='o', markersize=6, linestyle='none',)
plt.xlabel("x distance (m)")
plt.ylabel("y distance (m)")
plt.grid(True)
plt.show()

