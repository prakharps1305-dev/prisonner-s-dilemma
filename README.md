# prisoner's dilemma

An evolutionary iterated prisoner's dilemma simulation, written from scratch in Python.

30 agents, 8 strategies. Each generation they pair off at random and play 200 rounds. Scores are tallied across all pairings, the highest scorer's strategy is copied, the lowest scorer's is replaced. Repeat.

The browser visualiser (`blobs.html`) is a JavaScript port of the same rules, built so it runs in a tab.

---

## The game

Two players, simultaneous choice: cooperate (`C`) or defect (`D`).

|            | Opponent C | Opponent D |
|------------|-----------|-----------|
| **You C**  | 3         | 0         |
| **You D**  | 5         | 1         |

Defecting always pays more in a single round. Both players reasoning that way land on 1 each, when mutual cooperation pays 3. Iterate the game and the future acquires weight — retaliation becomes possible, so cooperation becomes possible.

---

## Files

| File | What it does |
|---|---|
| `interaction.py` | Payoff lookup and a random move generator. |
| `multi_interactions.py` | The match engine (`play_match`) and all 8 strategies. |
| `tally.py` | Population setup, the generation loop, and selection. |
| `blobs.html` | Browser visualiser — JS port of the above. |

Run it:

```bash
python tally.py
```

---

## Strategies

| Strategy | Behaviour |
|---|---|
| `always_defect` | Betrays every round. |
| `always_corporate` | Cooperates unconditionally. |
| `tit_for_tat` | Cooperates first, then copies the opponent's last move. |
| `grudger` | Cooperates until betrayed once, then defects forever. |
| `random_bot` | Coin flip each round. |
| `forgiving_tit_for_tat` | Retaliates only after two defections in a row. |
| `detective` | Probes with `C, D, C, C`. Plays tit-for-tat if the opponent retaliated; defects forever if they didn't. |
| `optimist` | Random until the opponent cooperates once, then cooperates — unless defected on three times in a row, in which case it drops back to random. |

`optimist` is my own.

---

## Results

**Under "loser of each match copies the winner":** always-defect swept the population in four generations. Cooperation never appeared.

The reason is that tit-for-tat can never win a head-to-head match — it only mirrors, so it ties at best and loses whenever it's exploited once. Under a rule that spreads match winners, a strategy that never wins a match can never spread, regardless of how much total value it generates.

**Under Axelrod's rule (total score across all opponents):**

```
gen  0  always_corporate 6  tit_for_tat 6  optimist 5  always_defect 4  ...
gen 12  detective 7  tit_for_tat 6  grudger 5  optimist 5  always_defect 0
gen 29  detective 19  tit_for_tat 7  optimist 3  random_bot 1
```

Always-defect bloomed early, exhausted the naive cooperators, and starved by generation 12. The surviving population converged on mutual cooperation without a single agent being programmed to be nice.

Detective won rather than tit-for-tat — my strategy pool contained more exploitable agents than Axelrod's did, and detective is built to find exactly those. Tit-for-tat never dominated and never died.

Same payoffs, same agents, opposite outcome. Cooperation's survival depended on how selection worked, not on the payoff matrix.

---

## Inspiration

- Ben Polak's [Game Theory lectures](https://oyc.yale.edu/economics/econ-159) at Yale
- [Primer](https://www.youtube.com/@PrimerBlobs)'s simulation videos
- Robert Axelrod's 1980 tournament
