from machine import Pin
from time import sleep

firstLED=Pin(16,Pin.OUT)
secondLED=Pin(15,Pin.OUT)
thirdLED=Pin(17,Pin.OUT)
fourthLED=Pin(14,Pin.OUT)

while True:
   firstLED.toggle()
   secondLED.toggle()
   thirdLED.toggle()
   fourthLED.toggle()
   sleep(.1)


