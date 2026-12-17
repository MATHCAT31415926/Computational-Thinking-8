import time
ply = ""
hob = ""
hot = ""
fob = ""
eos = ""
cof = ""
boe = ""

def stop():
    if ply == "yesn't" or hob == "yesn't" or hot == "yesn't" or fob == "yesn't" or eos == "yesn't" or cof == "yesn't" or boe == "yesn't":
        print("                    000  000                                                        000      ")            
        print("111                 111  111                                                        111      ")               
        print("222        2222     222  222    222              2222    222 222  222222222222      222   2222    22222222  ")
        print("333333   33   333   333  333  333  333         333     333   333   333  33  333  333333 33   333   333  333 ")
        print("444  444 444444444  444  444 444    444       444     444    444   444  44  444 44  444 444444444  444  444 ")
        print("55   555 55         555  555  555  555         555     555   555   555  55  555 55  555 55         555  555 ")
        print("666  666  666666   6666 6666    666              6666   666666666 6666  66  666  666666  666666   6666  666 ")
                                                                                                            
    else:
        print("error, you lose.")
    quit()

print("welcome to the game")
time.sleep(.5)
print("your answers will be one word only.")
time.sleep(.5)
print("[[CrAzY tRaNsFeR mUsIc]]")
time.sleep(3)
ply = input("do you want to play? ")
if ply == "no":
    time.sleep(1)
    print("good choice.")
    time.sleep(1)
    print("the only way to win...")
    time.sleep(1)
    print("is not to play.")
    quit()
elif ply == "No":
    time.sleep(1)
    print("good choice.")
    time.sleep(1)
    print("the only way to win...")
    time.sleep(1)
    print("is not to play.")
    quit()
elif ply == "unexpected":
    print("yes")
elif ply == "yesn't":
    stop()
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
            stop()
    else:
        stop()
elif hob == "buy":
    eos = input("you have no money. You you want to earn it or steal it? ")
    if eos == "earn":
        cof = input("Do you want a job in coding or farming? ")
        if cof == "coding":
            print("AI took all the coding jobs.")
            time.sleep(.5)
            print("You starve to death.")
            time.sleep(.5)
            print("you lose.")
            quit()
        elif cof == "farming":
            print("you move to the country.")
            time.sleep(.5)
            print("your crops die from polution.")
            time.sleep(.5)
            print("you lose.")
            quit()
        else:
            stop()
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
            stop()
    else:
        stop()
else:
    stop()