# Poker Equity Calculator

The calculator that estimates the chances of winning a Texas Hold'em hand by using Monte Carlo simulation.

## How it works (Planned)

1. Remove every known card from the 52-card deck
2. Shuffle the remaining cards
3. Deal the opponent 2 random cards and finish the board
4. Pick each player's best 5 of 7 cards and compare them
5. Repeat 10,000 times and count wins, ties and losses

Win chance = wins / trials

**Accuracy:** error shrinks with the square root of the number of
trials. 10,000 trials gives about ±1%, which is enough for any real
decision. The number of trials is adjustable.

**Assumption:** the opponent could hold any two cards with equal
probability. Real players don't, so the result is your chance
against a random hand. Opponent ranges are a possible extension.

**Status:** In progress. The card parser is done; the simulation is being built.
