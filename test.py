from cards import parse_card, parse_cards, make_deck, remaining_deck
from poker import count_ranks, is_flush, is_straight, tiebreakOrder, evaluate_5, best_hand, winner

def h(*texts):                       # Created to save more time
    return parse_cards(list(texts))   

def check_raises(func, *args):         # Error checking: If error is arised, it is passed if not, then there is a problem in the program
    try:
        func(*args)
    except ValueError:
        return
    raise AssertionError(f"{func.__name__}{args} should have raised ValueError")


# ---------- parse_card ----------
parse_tests = [
    ("spade a",    (14, 's')),
    ("Heart 10",   (10, 'h')),   # capital letter (Making sure the function h works)
    ("clover j",   (11, 'c')),
    ("diamond queen", (12, 'd')),  # full word (Making sure the function h works)
    ("SPADE KING", (13, 's')),
]
for text, expected in parse_tests:
    assert parse_card(text) == expected, f"parse_card failed on {text!r}"

# Common bad inputs
check_raises(parse_card, "star a")        # bad shape
check_raises(parse_card, "spade z")       # bad number
check_raises(parse_card, "spade")         # too few words
check_raises(parse_card, "spade a k")     # too many words
check_raises(parse_cards, ["spade a", "heart k", "Spade Ace"])   # repeated card

# ---------- deck ----------
assert len(make_deck()) == 52, "deck should have 52 cards"
assert len(set(make_deck())) == 52, "deck should have no duplicates"

known = [(14, 's'), (13, 'h')]           # testing a scenario
rest = remaining_deck(known)
assert len(rest) == 50, "remaining_deck should remove 2 cards"
assert (14, 's') not in rest and (13, 'h') not in rest, "known cards should be removed"

# ---------- count_ranks ----------
count_tests = [
    (["spade k", "heart k", "diamond k", "clover 5", "spade 5"], {13: 3, 5: 2}),
    (["spade k", "heart q", "diamond 9", "clover 7", "spade 5"], {13: 1, 12: 1, 9: 1, 7: 1, 5: 1}),
]
for texts, expected in count_tests:
    assert count_ranks(h(*texts)) == expected, f"count_ranks failed on {texts}"

# ---------- is_flush ----------
flush_tests = [
    (["heart 2", "heart 7", "heart 9", "heart j", "heart a"], True),
    (["heart 2", "spade 7", "heart 9", "heart j", "heart a"], False),
]
for texts, expected in flush_tests:
    assert is_flush(h(*texts)) == expected, f"is_flush failed on {texts}"

# ---------- is_straight ----------
straight_tests = [
    (["spade 5", "heart 6", "diamond 7", "clover 8", "spade 9"],  True),   # normal
    (["spade 10", "heart j", "diamond q", "clover k", "spade a"], True),   # ace high
    (["spade a", "heart 2", "diamond 3", "clover 4", "spade 5"],  True),   # wheel (ace low)
    (["spade q", "heart k", "diamond a", "clover 2", "spade 3"],  False),  # no wrapping
    (["spade 5", "heart 6", "diamond 9", "clover j", "spade k"],  False),  # starts in a row, then breaks
    (["spade k", "heart k", "diamond k", "clover 5", "spade 5"],  False),  # pairs
]
for texts, expected in straight_tests:
    assert is_straight(h(*texts)) == expected, f"is_straight failed on {texts}"

# ---------- tiebreakOrder ----------
order_tests = [
    ({12: 2, 14: 1, 13: 1, 11: 1},        [12, 14, 13, 11]),   # pair first, then kickers
    ({13: 3, 5: 2},                       [13, 5]),            # full house
    ({13: 2, 9: 2, 5: 1},                 [13, 9, 5]),         # two pair
    ({14: 1, 11: 1, 9: 1, 7: 1, 2: 1},    [14, 11, 9, 7, 2]),  # high card
]
for counts, expected in order_tests:
    assert tiebreakOrder(counts) == expected, f"tiebreakOrder failed on {counts}"

# ---------- evaluate_5: one per score ----------
score_tests = [
    (["spade 10", "spade j", "spade q", "spade k", "spade a"],   10),  # royal flush
    (["heart 5", "heart 6", "heart 7", "heart 8", "heart 9"],     9),  # straight flush
    (["spade a", "spade 2", "spade 3", "spade 4", "spade 5"],     9),  # wheel straight flush, NOT royal
    (["spade k", "heart k", "diamond k", "clover k", "spade 5"],  8),  # four of a kind
    (["spade k", "heart k", "diamond k", "clover 5", "spade 5"],  7),  # full house
    (["heart 2", "heart 7", "heart 9", "heart j", "heart a"],     6),  # flush
    (["spade 5", "heart 6", "diamond 7", "clover 8", "spade 9"],  5),  # straight
    (["spade 10", "heart j", "spade q", "spade k", "spade a"],    5),  # 10 to A, mixed suits: just a straight
    (["spade k", "heart k", "diamond k", "clover 9", "spade 5"],  4),  # three of a kind
    (["spade k", "heart k", "diamond 9", "clover 9", "spade 5"],  3),  # two pair
    (["spade k", "heart k", "diamond 9", "clover 7", "spade 5"],  2),  # one pair
    (["spade k", "heart q", "diamond 9", "clover 7", "spade 5"],  1),  # high card
]
for texts, expected in score_tests:
    result = evaluate_5(h(*texts))
    assert result[0] == expected, f"evaluate_5 failed on {texts}: got {result}"

# ---------- tie-breaks: first hand should beat the second ----------
beats_tests = [
    (["spade k", "heart k", "diamond 9", "clover 7", "spade 5"],     # pair of K
     ["spade q", "heart q", "diamond a", "clover k", "spade j"]),    # beats pair of Q
    (["spade k", "heart k", "diamond a", "clover 7", "spade 3"],     # pair of K, A kicker
     ["clover k", "diamond k", "heart q", "spade 9", "heart 8"]),    # beats pair of K, Q kicker
    (["spade k", "heart k", "diamond 9", "clover 9", "spade 5"],     # two pair, 5 kicker
     ["clover k", "diamond k", "heart 9", "spade 9", "heart 4"]),    # beats same two pair, 4 kicker
    (["spade k", "heart k", "diamond k", "clover 5", "spade 5"],     # Ks full of 5s
     ["spade q", "heart q", "diamond q", "clover a", "spade a"]),    # beats Qs full of As
    (["spade 2", "heart 3", "diamond 4", "clover 5", "spade 6"],     # 6-high straight
     ["spade a", "heart 2", "diamond 3", "clover 4", "spade 5"]),    # beats the wheel
    (["heart 2", "heart 7", "heart 9", "heart j", "heart a"],        # flush
     ["spade 10", "heart j", "diamond q", "clover k", "spade a"]),   # beats a straight
]
for stronger, weaker in beats_tests:
    a = evaluate_5(h(*stronger))
    b = evaluate_5(h(*weaker))
    assert a > b, f"{stronger} should beat {weaker}: got {a} vs {b}"

# same numbers, different suits → exact tie
assert evaluate_5(h("spade k", "heart q", "diamond 9", "clover 7", "spade 5")) == \
       evaluate_5(h("heart k", "diamond q", "clover 9", "spade 7", "heart 5")), "same numbers should tie"

# ---------- best_hand ----------
assert best_hand(h("spade a", "heart a", "spade k", "diamond k", "clover k", "spade 2", "heart 7")) \
       == (7, [13, 14]), "best_hand should find Ks full of As"
assert best_hand(h("spade 2", "heart 5", "diamond 6", "clover 7", "spade 8", "heart 9", "diamond k")) \
       == (5, [9, 8, 7, 6, 5]), "best_hand should find the hidden 9-high straight"
assert best_hand(h("heart 2", "heart 7", "heart 9", "heart j", "heart a", "spade k", "clover 3"))[0] \
       == 6, "best_hand should find the flush"

# ---------- winner ----------
board = h("spade k", "heart 9", "diamond 5", "clover 3", "spade 2")
assert winner(h("heart k", "diamond a"), h("clover k", "heart q"), board) == "me", "Ace kicker should win"
assert winner(h("clover k", "heart q"), h("heart k", "diamond a"), board) == "opponent", "Queen kicker should lose"

board = h("spade 10", "spade j", "spade q", "spade k", "spade a")  # board == royal flush
assert winner(h("heart 2", "heart 3"), h("clover 4", "diamond 5"), board) == "tie", "both play the royal flush"

print ("All tests are passed. No errors.")