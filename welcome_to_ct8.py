import os

os.system("clear")
def prin():
    print("1. I have been to Canada twice")
    print("2. I once accidentaly drank wine")
    print("3. my middle name is 5 letters")
    print("\n")
prin()

print("enter the number of the lie!")

def what():
    lie = input()
    if(int(lie) == 3):
        os.system("clear")
        print("Very nice!")
    elif(int(lie)>3 or int(lie)<1):
        os.system("clear")
        prin()
        print("What?")
        what()
    else:
        os.system("clear")
        prin()
        print("Nope!")
        what()

what()