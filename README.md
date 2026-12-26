# Poker Equity Calculator

A Python calculator that estimates the chance of winning a Texas Hold'em hand from the cards seen, using Monte Carlo simulation.

## How it works 

The program simulates the hand 10,000 times to calculate the win rates.

1. Remove every known card from the 52-card deck
2. Shuffle the remaining cards
3. Deal the opponent 2 random cards and finish the board
4. Pick each player's best 5 of 7 cards and compare them
5. Count wins and ties.

Each 5-card hand is scored from 1 (high card) to 10 (royal flush), with a tie-break list so hands of the same type compare correctly.

- **Win chance** = wins ÷ trials
- **Tie chance** = ties ÷ trials

## Why Monte Carlo?

Checking every possible outcome would give an exact win rate, but the number of outcomes grows quickly earlier in the hand. There are only 990 possible outcomes when all five board cards are displayed, but about 2.1 billion outcomes when no board cards are shown. Scoring all of them would take hours in Python. Instead, the calculator samples 10,000 random outcomes. This takes a few seconds and is accurate to about ±1%, which is precise enough for real decisions at the table.

## Accuracy

Equity: win + tie ÷ 2

Example:

| Hand | Win | Tie | Equity | Known equity |
|---|---|---|---|---|
| A♠ A♥ | 85.0% | 0.5% | 85.3% | ~85% |
| A♠ K♠ | 66.0% | 1.7% | 66.9% | ~67% |
| 7♠ 2♦ | 31.6% | 5.7% | 34.4% | ~35% |

All results are within ± 1% of known equity. 

**Assumption:** Results are against one opponent who could hold any two cards with equal chance, so they show your odds against a random hand, not a specific player.

## How to run

- Run `python main.py`. 
- Enter cards like `spade a, heart k`. 
- **Suits (shapes)**: spade, heart, diamond, clover
- **Numbers**: 2-10, j, q, k, a (or full words)

## Tests

`python test_poker.py` covers every hand type, tie-breaks, best 5 of 7, and rejecting invalid inputs.

## Files

| File | Holds |
|---|---|
| `cards.py` | Card input, deck, remaining cards |
| `poker.py` | Hand scoring, best hand, winner, win rate |
| `main.py` | Stage-by-stage input and output |
| `test_poker.py` | Test suite |

## Planned features

- Multiple opponents
- Web version