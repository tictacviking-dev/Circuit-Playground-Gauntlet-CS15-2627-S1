import time
from adafruit_circuitplayground import cp
cp.pixels.brightness = 0.3
colors = [(255, 0, 0), (255, 128, 0), (255, 255, 0), (128, 255, 0), (0, 255, 0),
          (0, 255, 255), (0, 0, 255), (128, 0, 255), (255, 0, 255), (255, 0, 128)]

offset = 0


while True:
    for i in range(10):
        n = i + offset
        if n > 9:
            n = n - 10
        cp.pixels[i] = colors[n]
    if cp.switch:
        offset = offset + 1
        if offset > 9:
            offset = 0
    else:
        offset = offset - 1
        if offset < 0:
            offset = 9
    time.sleep(0.1)
    pass