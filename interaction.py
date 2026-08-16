import random
def choice():
    choice = random.choice(["C","D"])
    return choice

def consequence(choice_1, choice_2):
    if choice_1 == choice_2 and choice_1 == "C":
        return 3
    elif choice_1 == choice_2 and choice_1 == "D":
        return 1
    elif choice_1=="C" and choice_2=="D":
        return 0
    elif choice_1=="D" and choice_2=="C":
        return 5


