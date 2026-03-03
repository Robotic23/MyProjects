from vpython import *
import matplotlib.pyplot as plt

ball = sphere(pos=vector(0, 10, 0),
              radius=0.5,
              color=color.green)
floor = box(pos=vector(0,0,0),
            size=vector(10,0.5,10),
            color = color.red)

ball.v = vector(0, 0, 0)
g = vector(0, -9.8, 0)
dt = 0.01
t = 0

t_list = []
v_list = []

while t<15:
    rate(100)

    ball.v = ball.v + g * dt
    ball.pos +=  ball.v * dt
    t = t + dt

    t_list.append(t)
    v_list.append(ball.pos.y)


    if ball.pos.y <= floor.pos.y + 0.5:
        ball.v.y = -ball.v.y * 0.85

plt.figure()
plt.plot(t_list, v_list, marker='o', markerfacecolor = 'blue', color = 'blue')
plt.title('Bouncing Ball')
plt.xlabel('Time')
plt.ylabel('Ball.pos.y')
plt.show()


