import random



# Present dice options, standard DND dice numbers.
# Have the user click/enter which dice they want to roll.  User enters what dice to roll defined by 1-10 for example. 1 = d4 and so on.
# Have a modifier, default is 0.
# Modifier can accept any number, asked for after dice number is entered.
# Roll the dice with the modifier given, give the result, stop the roll after the result is given.
# Optional for later; import a given character sheet, pull information from the sheet and use those numbers 
# to perform the rolls
# Maybe define each roll (i.e., dex save, attack roll, etc)
# In GUI when added, change from entering #'s to an up/down selector.



def dice(sides:int): # Roll a dice with a given number of sides
    """Define the d20 and roll it"""
    roll = random.randint(1, sides) 
    print (roll)
allowed=[4, 6, 8, 10, 12, 20, 100]
print ("Roll a 4, 6, 8, 10, 12, 20, 100, or type 'quit' to exit the program.")
while True:
    choice = input("Which dice do you want to roll? ")
    if choice.lower() == "quit":
        break
    try:
        sides=(int(choice))
    except ValueError:
        print ("Type a number or type 'quit'")
        continue
    if sides in allowed:
       dice(sides)
    else:
        print("Roll a standard DnD die.")
    



    
