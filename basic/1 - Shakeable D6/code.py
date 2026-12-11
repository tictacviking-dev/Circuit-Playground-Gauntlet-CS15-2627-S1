import random
from adafruit_circuitplayground import cp
cp.pixels.brightness = 0.3

while True:
    if cp.shake():
        cp.pixels.fill((0, 0, 0))
        roll = random.randint(1, 6)
        for i in range(roll):
            cp.pixels[i] = (0, 0, 255)
    pass