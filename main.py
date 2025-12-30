import turtle
import random
import math

from particle import *
from globals import *

# Window
turtle.colormode(255)
window = turtle.Screen()
window.setup(width, height)
window.bgcolor(BLACK)
window.tracer(0)

# Particles

particles = []
def rule(p1_list, p2_list, g, min_r, max_r):
    for p1 in p1_list:
        ax = 0
        ay = 0

        for p2 in p2_list:
            dx = p2.position[0] - p1.position[0]
            dy = p2.position[1] - p1.position[1]
            dist = math.sqrt(dx*dx + dy*dy) + 0.01

            if min_r < dist < max_r:
                acceleration = g / dist

                ax += acceleration * dx / dist
                ay += acceleration * dy / dist


        # Apply forces
        p1.velocity[0] = (p1.velocity[0] + ax) * particle_speed
        p1.velocity[1] = (p1.velocity[1] + ay) * particle_speed

        # Damping
        p1.velocity[0] *= 0.985
        p1.velocity[1] *= 0.985

        p1.position = (
            p1.position[0] + p1.velocity[0],
            p1.position[1] + p1.velocity[1]
        )

        # Bounds
        if p1.position[0] < -width/2: p1.position = (-width/2, p1.position[1])
        if p1.position[0] >  width/2: p1.position = ( width/2, p1.position[1])
        if p1.position[1] < -height/2: p1.position = (p1.position[0], -height/2)
        if p1.position[1] >  height/2: p1.position = (p1.position[0],  height/2)


def create(number, color):
    particles_group = []
    for i in range(number):
        random_position = [random.randint(-width/2, width/2), random.randint(-height/2, height/2)]
        particles_group.append(Particle(random_position, [0, 0], color))
    particles.extend(particles_group)

    return particles_group

def visualize(matters):
    turtle.hideturtle()
    turtle.penup()
    # turtle.colormode(255)
    for matter in matters:
        turtle.setposition(matter.position)
        turtle.dot(5, matter.color)

def quit():
    turtle.bye()

def update():
    window.reset()
    visualize(particles)

    # Make New Rules!

    # rule(p1, p2, g) 
    # g < 0: make p1 repell away from particles in the radius of r p2 by the force of g;
    # g > 0: make p1 attract to particles in the radius of r p2 by the force of g;

    # cells?

    rule(green, green, 7.5, 0, 130)
    rule(green, blue, 3.0, 25, 120)
    rule(green, white,  2.5, 25, 150)
    rule(green, red,   -9.0, 25, 110)

    rule(blue, blue,  -6.0, 0, 90)
    rule(blue, green,  8.0, 25, 120)
    rule(blue, white,  3.0, 25, 130)
    rule(blue, red,   -8.5, 25, 100)

    rule(white, white, -8.0, 0, 250)
    rule(white, green,  9.5, 25, 160)
    rule(white, blue,  -3.5, 25, 120)
    rule(white, red,    3.0, 25, 140)

    rule(red, red,    -4.5, 0, 120)
    rule(red, green,   1.00, 25, 150)
    rule(red, blue,    12.5, 25, 130)
    rule(red, white,   14.0, 25, 150)

    window.update()

# Make New Colored Particles!

# create(n, c) --- define colors at globals.py
# create n number of c colored particles randomly on window

############################
green = create(800, GREEN)
blue  = create(900, BLUE)
white = create(700,  WHITE)
red   = create(1000,  RED)



############################

try:
    while simulating:
        update()
except Exception:
    pass