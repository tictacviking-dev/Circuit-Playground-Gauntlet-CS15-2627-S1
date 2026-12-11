from adafruit_circuitplayground import cp
cp.pixels.brightness = 0.3

while True:
    x, y, z = cp.acceleration
    if x > 1:
        cp.pixels.fill((255, 0, 0))
        cp.start_tone(300)
    elif x < -1:
        cp.pixels.fill((0, 0, 255))
        cp.start_tone(400)
    elif y > 1:
        cp.pixels.fill((255, 255, 0))
        cp.start_tone(500)
    elif y < -1:
        cp.pixels.fill((255, 0, 255))
        cp.start_tone(600)
    else:
        cp.pixels.fill((0, 255, 0))
        cp.stop_tone()
    pass