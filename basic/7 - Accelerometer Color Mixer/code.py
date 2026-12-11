from adafruit_circuitplayground import cp
cp.pixels.brightness = 0.3

while True:
    x, y, z = cp.acceleration
    red = min(255, int(abs(x) * 26))
    green = min(255, int(abs(y) * 26))
    blue = min(255, int(abs(z) * 26))
    cp.pixels.fill((red, green, blue))
    pass