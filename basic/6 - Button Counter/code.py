import time
from adafruit_circuitplayground import cp
cp.pixels.brightness = 0.3
count = 0

while True:
    if cp.button_a and count < 19:
        count = count + 1
        time.sleep(0.3)
    if cp.button_b and count > 0:
        count = count - 1
        time.sleep(0.3)
    cp.pixels.fill((0, 0, 0))
    ones = count
    if count >= 10:
        cp.pixels[9] = (255, 0, 0)
        ones = count - 10
    for i in range(ones):
        cp.pixels[i] = (0, 0, 255)
    pass