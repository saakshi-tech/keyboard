from machine import Pin
import time
#Define row pins as output
rows=[Pin(0,Pin.OUT),Pin(1,Pin.OUT),
      Pin(2,Pin.OUT),Pin(3,Pin.OUT)]
#Define column pins as input with pull-down
cols=[Pin(4,Pin.IN,Pin.PULL_DOWN),
      Pin(5,Pin.IN,Pin.PULL_DOWN),
      Pin(6,Pin.IN,Pin.PULL_DOWN),
      Pin(7,Pin.IN,Pin.PULL_DOWN)]
#Key map
keys=[
    ['1','2','3','A'],
    ['4','5','6','B'],
    ['7','8','9','C'],
    ['*','0','#','D']
    ]

while True:
    for i in range(4):
        #set all rows LOW
        for r in rows:
            r.value(0)
            # set current row HIGH
            rows[i].value(1)
            
        for j in range(4):
            if cols[j].value()==1:
                print("Key Pressed:",keys[i][j])
                time.sleep(0.3)#debounce delay