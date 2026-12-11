from adafruit_circuitplayground import cp
cp.pixels.brightness = 0.3

while True:
    if cp.light < 20:
        cp.pixels.fill((255, 255, 255))
    else:
        cp.pixels.fill((0, 0, 0))
    pass