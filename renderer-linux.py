import os # allow for screen-clearing
import time # allow for time
import random

os.system("clear") # removes bash bar

l=50
r=0
for i in range(100): # 100 itterations
    for j in range(l): # each .1 seconds, it adds a -
        print(" ", end="")
    if (r<0):
        print("<", end="")
    elif (r>0):
        print(">", end="")
    else:
        print("|", end="")
    print("\n")
    time.sleep(.1)
    os.system("clear")
    r = r+random.randint(-1,1)
    l = l+r
    