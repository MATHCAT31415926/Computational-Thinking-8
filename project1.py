import time

def name():
    h = input ("Enter name ")
    print(f"incorrect, your name is not {h}")
    j = input ("Press 1 to re-enter name \nPress 2 to call tech support\n")
    if (j == "1"):
        name()
    elif (j == "2"):
        print(f"Hello, {h}, how can I help you?")
        j = input()
        if "name" in j:
            print(f"Thank you, {h}, I will re-direct you to the name department.")
            time.sleep(3)
            print("Hi! You have reached the name department, how can I help?")
            k = input()
            print("Thank you, can you read me the error you encountered?")
            j = input()
            if "incorrect" in j:
                print(f"Yes, well I suppose your name isn't {h}")
                print("Would you like to change it?")
                j = input()
                if "yes" in j.lower():
                    print("Ok, I'll transfer you over to the name change department.")
                    time.sleep(3)
                    print(f"Hello, this is the name change department, I understand you said \"{k}\" would you like to change your name?")
                    j = input()
                    if "yes" in j.lower():
                        print("Wonderful, you'll just need to enter your current name.")
                        print("I'm going to transfer you over to the name change portal.")
                        time.sleep(3)
                        name()
                    else:
                        print(f"I'm sorry, I can't help with that, would you like me to transfer you to the \"{k}\" department")
                        j = input()
                        if "yes" in j.lower():
                            print("Wonderful, doing that now")
                            time.sleep(3)
                            print("Hi, this is the \"{k}\" department, how can I help?")
                            input()
                            print("Ok, thats wonderful but we need to do an authentication first.")
                            time.sleep(.5)
                            print("transfering you to the authenication portal now...")
                            time.sleep(3)
                            name()
                        else:
                            print("oh, well do you want to get lunch sometime?")
                            j = input()
                            if "yes" or "Yes" in j:
                                print("well too bad becuase I don't eat.")
                            else:
                                print("ok bye")
                else:
                    print("Well I suppose you're kind of out of luck. Maybe try it again.")
            else:
                print("That's not a valid error in the system, try again.")
        else:
            print(f"Sorry, I don't know anything. Try turning it on and off again.")
    else:
        print("Please enter a number between 1 and 2")
name()