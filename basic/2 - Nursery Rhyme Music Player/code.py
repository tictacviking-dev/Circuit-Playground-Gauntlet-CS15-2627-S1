import time
from adafruit_circuitplayground import cp
notes = [262, 262, 392, 392, 440, 440, 392, 349, 349, 330, 330, 294, 294, 262]

while True:
    if cp.button_a or cp.button_b:
        for note in notes:
            cp.play_tone(note, 0.4)
            time.sleep(0.05)
    pass