import matplotlib.pyplot as plt
#help from ai
mass_rocket = 50000  # kg
fuel_mass = 120000  # kg
thrust = 3500000  # Newtons
burn_rate = 600  # kg/s
g = 9.8  # Gravity

t_list = []
h_list = []
v_list = []

height = 0
velocity = 0
time = 0
dt = 1

while fuel_mass > 0 and height >= 0:
    current_mass = mass_rocket + fuel_mass

    # Physics: F_net = Thrust - Weight
    weight = current_mass * g
    acceleration = (thrust - weight) / current_mass

    velocity += acceleration * dt
    height += velocity * dt
    fuel_mass -= burn_rate * dt
    time += dt

    t_list.append(time)
    h_list.append(height / 1000)  # Convert to km
    v_list.append(velocity)


plt.plot(t_list, v_list, color='orange', label='Velocity (m/s)')
plt.plot(t_list, [h * 10 for h in h_list], color='blue', label='Height (km x 10)')
plt.axhline(7800, color='red', linestyle='--', label='Target Orbital Velocity (7800 m/s)')
plt.title("Rocket Flight Simulation")
plt.xlabel("Time (s)")
plt.ylabel("Value (Speed in m/s)")
plt.legend()
plt.grid(True)
plt.show()

print(f"Final Velocity: {velocity:.2f} m/s")
print(f"Final Altitude: {height / 1000:.2f} km")