from machine import Pin
from time import sleep

LEDs = [Pin(15, Pin.OUT),Pin(14, Pin.OUT),Pin(13, Pin.OUT),Pin(12, Pin.OUT)]

while True:
    for number in range(16): #because we need to display 15
        for bit in range (4): #because we have 4 switches
            LEDs[bit].value((number>>bit)&1)
        sleep(.5)
