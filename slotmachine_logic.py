import random

# Weighted symbols
SYMBOLS = ["🍒", "🍋", "🍇", "🔔", "⭐", "🃏"]
WEIGHTS = [5, 4, 3, 2, 1, 1]  # wilds & stars rare

PAYOUTS = {
    "🍒": 1,
    "🍋": 2,
    "🍇": 4,
    "🔔": 6,
    "⭐": 10,
    "🃏": 8,   # wild payout when all 3 wilds
}

stats = {
    "total_spins": 0,
    "total_bet": 0,
    "total_won": 0,
}

# ---------------------------------------------------------
# Generate a 3x3 grid (3 columns × 3 rows)
# ---------------------------------------------------------
def random_symbol():
    return random.choices(SYMBOLS, weights=WEIGHTS, k=1)[0]

def generate_grid():
    return [[random_symbol() for _ in range(3)] for _ in range(3)]

# ---------------------------------------------------------
# Calculate winnings
# ---------------------------------------------------------
def evaluate(grid, row, bet):
    """Check if a row is a win (3 in a row or wild substitution)."""

    a, b, c = grid[row]

    # If all 3 match normally
    if a == b == c:
        return PAYOUTS[a] * bet

    # Wild-handling: treat wild as joker
    symbols_no_wild = [x for x in [a, b, c] if x != "🃏"]

    if len(symbols_no_wild) == 1:
        # 2 wilds + 1 normal
        sym = symbols_no_wild[0]
        return PAYOUTS[sym] * bet

    if len(symbols_no_wild) == 2 and symbols_no_wild[0] == symbols_no_wild[1]:
        # 1 wild + 2 matching
        sym = symbols_no_wild[0]
        return PAYOUTS[sym] * bet

    return 0

# ---------------------------------------------------------
# Main round
# ---------------------------------------------------------
def play_round(balance, bet, lines):
    grid = generate_grid()

    # Enabled rows based on "lines"
    enabled_rows = {
        1: [1],         # center
        2: [0, 1],      # top + center
        3: [0, 1, 2]    # all rows
    }[lines]

    winnings = 0
    winning_lines = []

    for r in enabled_rows:
        w = evaluate(grid, r, bet)
        if w > 0:
            winnings += w
            winning_lines.append(f"Row {r + 1}")

    new_balance = balance - (bet * lines) + winnings

    stats["total_spins"] += 1
    stats["total_bet"] += bet * lines
    stats["total_won"] += winnings

    return {
        "grid": list(map(list, zip(*grid))),  # convert to columns
        "winnings": winnings,
        "winning_lines": winning_lines,
        "new_balance": new_balance
    }
