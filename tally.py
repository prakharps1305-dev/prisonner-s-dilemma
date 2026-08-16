import interaction
from collections import Counter
import random
import multi_interactions
strategies = [multi_interactions.always_defect ,multi_interactions.tit_for_tat, multi_interactions.grudger, multi_interactions.random_bot, multi_interactions.always_corporate,multi_interactions.detective, multi_interactions.forgiving_tit_for_tat, multi_interactions.optimist ]
agents = [random.choice(strategies) for _ in range(30)]

def run_generation(agents):
    totals = [0] * len(agents)
    for _ in range(5):          # 5 rounds of random pairings
        order = list(range(len(agents)))
        random.shuffle(order)
        for i in range(0, len(order), 2):
            a, b = order[i], order[i+1]
            sa, sb, _, _ = multi_interactions.play_match(agents[a], agents[b], 200)
            totals[a] += sa
            totals[b] += sb



    best = totals.index(max(totals))
    worst = totals.index(min(totals))
    agents[worst] = agents[best]

for gen in range(30):
    run_generation(agents)
    print(gen, Counter(a.__name__ for a in agents))