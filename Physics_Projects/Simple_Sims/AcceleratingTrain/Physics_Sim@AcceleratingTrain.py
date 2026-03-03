import matplotlib.pyplot as plt


u_initial = 0
a = 10
r = -10
dt = 1

t_list = []
v_list = []

# --- Phase 1: Acceleration (0 to 5 seconds) ---
current_v = u_initial
for t in range(0, 6):
    v = u_initial + (a * t)
    t_list.append(t)
    v_list.append(v)
    current_v = v

# --- Phase 2: Retardation (6 to 10 seconds) ---
# The 'u' for this phase is 'current_v'
u_phase2 = current_v

for t in range(1, 6):
    # Time continues from 6, 7, 8...
    # But for the formula v = u + at, we use the time passed in THIS phase
    v = u_phase2 + (r * t)
    t_list.append(5 + t)
    v_list.append(v)



plt.plot(t_list, v_list, color='purple', marker='o', linewidth=2)
plt.title("Real-Life Journey: Acceleration followed by Retardation")
plt.xlabel("Total Time (s)")
plt.ylabel("Velocity (m/s)")
plt.grid(True)
plt.show()