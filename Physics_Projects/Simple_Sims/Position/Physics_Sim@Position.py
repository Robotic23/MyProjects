import matplotlib.pyplot as plt

#Variables
u = 0 #intial velocity = 0
a = 1 # acceleration = 1
total_time = 10 # taken total time = 10s

t_list = []
S_list = []
v_list = []

for t in range(total_time+1):
    S = (u*t) + (0.5*a*t**2)
    v = u + a*t

    t_list.append(t)
    S_list.append(S)
    v_list.append(v)

    print(f" t = {t} S = {S} v = {v}.")

#graph for velocity vs time
plt.figure()
plt.plot(t_list, v_list, marker='o', linestyle= 'solid', color = 'blue')
plt.title("Velocity vs Time")
plt.xlabel("Time (s) ")
plt.ylabel("Velocity (m/s)")
plt.grid(True)

#graph for displacement vs time
plt.figure()
plt.plot(t_list, S_list, marker='o', linestyle= 'solid', color = 'red')
plt.title("Displacement vs Time")
plt.xlabel("Time (s) ")
plt.ylabel("Displacement (m)")
plt.grid(True)
plt.tight_layout()
plt.show()



