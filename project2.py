import time

print("welcome to the game")
time.sleep(.5)
print("your answers will be one word only.")
time.sleep(.5)
print("[[CrAzY tRaNsFeR mUsIc]]")
time.sleep(3)
play = input("do you want to play? ")
if play == "no":
    time.sleep(1)
    print("good choice.")
    time.sleep(1)
    print("the only way to win...")
    time.sleep(1)
    print("is not to play.")
    quit()
hob = input("you need food, do you want to hunt it or buy it? ")
if hob == "hunt":
    hot = input("The only thing around is humans and trees. ")
    if hot == "humans":
        print("you are arrested by the police.")
        time.sleep(.5)
        print("you go to jail.")
        time.sleep(.5)
        print("the jail gets defunded.")
        time.sleep(.5)
        print("the jail runs out of food")
        time.sleep(.5)
        print("you die in a fight over food")
        time.sleep(.5)
        print("you lose")
        quit()
    elif hot == "trees":
        fob = input("do you want to eat the tree fruit or the tree bark? ")
        if fob == "fruit":
            print("the fruit has been poisoned by AI datacenters and pestisides.")
            time.sleep(.5)
            print("you die of poison")
            time.sleep(.5)
            print("you lose.")
            quit()
        elif fob == "bark":
            print("you choak on the bark and die.")
            time.sleep(.5)
            print("you lose")
            quit()
        else:
            print("error, you lose.")
            quit()
    else:
        print ("error, you lose.")
        quit()
elif hob == "buy":
    eos = input("you have no money. You you want to earn it or steal it? ")
    if eos == "earn":
        print("AI took all the jobs.")
        time.sleep(.5)
        print("You died of starvation.")
        time.sleep(.5)
        print("you lose.")
    elif eos == "steal":
        boe = input("do you want to rob the bank or Elon? ")
        if boe == "bank":
            print("you are arrested by the police.")
            time.sleep(.5)
            print("you go to jail.")
            time.sleep(.5)
            print("the jail gets defunded")
            time.sleep(.5)
            print("the jail runs out of food")
            time.sleep(.5)
            print("you die in a fight over food")
            time.sleep(.5)
            print("you lose.")
            quit()
        elif boe == "Elon":
            print("Elon is defended by the Russian mafia")
            time.sleep(.5)
            print("the Russian mafia kills you")
            time.sleep(.5)
            print("you lose")
            quit()
        else:
            print("error, you lose.")
            quit()
    else:
        print("error, you lose.")
        quit()
else:
    print("error, you lose.")
    quit()