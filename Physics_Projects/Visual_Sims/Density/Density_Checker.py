from vpython import *

scene = canvas(title="Density Checker", width=800, height=600)

tank = box(pos=vector(0, 0, 0), opacity=0.3, color=color.cyan, size=vector(8, 8, 8))
water_line = 4

mass_box = 12000  # Change this to 2500 to see it sink
volume_box = 2
water_density = 1000
box_density = mass_box / volume_box

side = volume_box ** (1 / 3)
cube = box(pos=vector(0, 6, 0), color=color.yellow, size=vector(side, side, side))

velocity = vector(0, 0, 0)
g = vector(0, -9.8, 0)
dt = 0.01

# This flag prevents the console from printing "FLOATING" forever
already_printed = False

while True:
    rate(100)
    acceleration = g

    # Check if bottom of cube hits water surface
    if cube.pos.y - (side / 2) < water_line:

        if box_density < water_density:
            # FLOATING LOGIC
            velocity = vector(0, 0, 0)
            acceleration = vector(0, 0, 0)
            # Position it so it displaces exactly its weight in water (Archimedes!)
            cube.pos.y = water_line + (side / 2) - (side * (box_density / water_density))

            if not already_printed:
                print(f"STATUS: FLOATING (Density: {box_density} kg/m³)")
                already_printed = True

        elif box_density > water_density:
            # SINKING LOGIC
            acceleration = g * 0.3  # Moving through water is slower
            if cube.pos.y - (side / 2) <= -4:  # Hits bottom of tank
                velocity = vector(0, 0, 0)
                acceleration = vector(0, 0, 0)
                cube.pos.y = -4 + (side / 2)

                if not already_printed:
                    print(f"STATUS: SUNK (Density: {box_density} kg/m³)")
                    already_printed = True
        else:
            # NEUTRAL LOGIC
            velocity = vector(0, 0, 0)
            acceleration = vector(0, 0, 0)
            if not already_printed:
                print("STATUS: NEUTRALLY BUOYANT")
                already_printed = True

    # Physics movement happens every frame
    velocity = velocity + acceleration * dt
    cube.pos = cube.pos + velocity * dt