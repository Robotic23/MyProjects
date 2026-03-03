Physics Engine & Aerospace Simulator
A comprehensive Python suite for simulating and visualizing physical laws. This project ranges from basic 1D kinematics to advanced 3D modeling with energy dissipation.

 Featured: 3D Bouncing Ball with Energy Loss
This module uses VPython to render a real-time 3D simulation of a ball falling under gravity and bouncing off a floor. Unlike basic simulations, this includes non-elastic collisions.

Key Physics:
Energy Dissipation: Each time the ball hits the floor, its velocity is multiplied by 0.85 (the Coefficient of Restitution), simulating energy lost to heat and sound.

3D Vector Math: Utilizes vpython vectors to handle 3D coordinates and velocities.

Real-time Rendering: Uses rate(100) to sync the simulation with real-world time.