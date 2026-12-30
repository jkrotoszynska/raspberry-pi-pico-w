from machine import Pin
from time import sleep

redLED=Pin(15,Pin.OUT)
redLED.value(1)

while True:
    for i in range(3):
        redLED.value(1)
        sleep(1)
        redLED.value(0)
        sleep(1)
    for i in range(3):
        redLED.value(1)
        sleep(3)
        redLED.value(0)
        sleep(1)
    for i in range(3):
        redLED.value(1)
        sleep(1)
        redLED.value(0)
        sleep(1)
    sleep(6)
    
