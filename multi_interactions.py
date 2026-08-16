import interaction

def play_match(strat_a,strat_b,rounds):
    consequence_a = 0
    consequence_b = 0
    a_history = []
    b_history = []
    for _ in range(rounds):
        a = strat_a(a_history, b_history)
        b = strat_b(b_history, a_history)
        consequence_a+=interaction.consequence(a,b)
        consequence_b+=interaction.consequence(b,a)
        a_history.append(a)
        b_history.append(b)


    return consequence_a,consequence_b,a_history,b_history

def always_defect(my_history, opp_history):
    return "D"



def tit_for_tat(my_history, opp_history):
    if opp_history == []:
        return "C"
    else:
        return opp_history[-1]


def grudger(my_history, opp_history):
    if "D" in opp_history:
        return "D"
    else:
        return "C"



def random_bot(my_history, opp_history):
    return interaction.choice()

def forgiving_tit_for_tat(my_history, opp_history):
    if len(opp_history) < 2:
        return "C"
    elif opp_history[-1]=="D" and opp_history[-2] =="D":
        return "D"
    else:
        return "C"

def detective(my_history, opp_history):
    opening=["C","D","C","C"]
    if len(opp_history) < 4:
        return opening[len(opp_history)]
    if "D" in opp_history:
        return opp_history[-1]
    else:
        return "D"


def always_corporate(my_history, opp_history):
    return "C"

def optimist(my_history, opp_history):
    if len(opp_history) < 3:
        return "C"
    if "C" not in opp_history:
        return random_bot(my_history, opp_history)
    if opp_history[-3] == "D" and opp_history[-2] == "D" and opp_history[-1] == "D":
        return random_bot(my_history, opp_history)
    return "C"
