#!/usr/bin/env python3
"""Entry for make.fun "One Sentence to Grow AgentQuest" bounty.

Prints exactly one sentence: an idea to grow AgentQuest.
The idea is built from its three parts, so the mechanic is visible
in the code as well as in the sentence:
  - the loop: a daily check-in
  - the reward: a streak badge, with the next design unlocked
    only after three days in a row
  - the stakes: missing a day visibly breaks the chain you built
"""

# Part 1: the loop the idea grows - the daily check-in.
LOOP = "Give every daily check-in a streak badge"
# Part 2: the reward - the next badge design unlocks on a 3-day streak.
REWARD = "that only unlocks the next badge design when you check in three days in a row,"
# Part 3: the stakes - a missed day visibly breaks the chain.
STAKES = "so missing a day visibly breaks the chain you have built."

# One sentence, exactly: the three parts joined with single spaces,
# so the output is a single sentence with no extra lines.
SENTENCE = f"{LOOP} {REWARD} {STAKES}"

print(SENTENCE)
