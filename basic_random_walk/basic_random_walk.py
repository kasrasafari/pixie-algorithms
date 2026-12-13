"""Algorithm 1 in Pixie (Eksombatchai et al., section 3.1, p. 3)."""

import random
from collections import Counter

from sample_graph import BOARDS, build_pin_index

QUERY = "Iced latte"
ALPHA = 0.4
N = 1000
SEED = 42
TOP_K = 5


def sample_walk_length(alpha, rng):
    """Draw a positive geometric length with stop probability alpha."""
    if not 0 < alpha <= 1:
        raise ValueError("alpha must be in (0, 1].")
    length = 1
    while rng.random() >= alpha:
        length += 1
    return length


def basic_random_walk(query, pin_boards, boards, alpha, n, rng):
    """Return V, including any visits back to the query Pin."""
    if query not in pin_boards:
        raise ValueError(f"Unknown query Pin: {query}")
    if n < 1:
        raise ValueError("N must be positive.")

    visits = Counter()
    total_steps = 0
    while total_steps < n:
        pin = query
        length = sample_walk_length(alpha, rng)
        for _ in range(length):
            board = rng.choice(pin_boards[pin])
            pin = rng.choice(boards[board])
            visits[pin] += 1
        # The budget is checked only after a complete walk.
        total_steps += length
    return visits


def recommendations(visits, query, top_k):
    candidates = [pin for pin in visits if pin != query]
    return sorted(candidates, key=lambda pin: (-visits[pin], pin))[:top_k]


def main():
    pin_boards = build_pin_index(BOARDS)
    visits = basic_random_walk(QUERY, pin_boards, BOARDS, ALPHA, N, random.Random(SEED))
    print(f"Query: {QUERY} | Target: {N} | Steps taken: {sum(visits.values())}")
    print("Rank  Pin                   Visits")
    for rank, pin in enumerate(recommendations(visits, QUERY, TOP_K), 1):
        print(f"{rank:>4}  {pin:<21} {visits[pin]:>6}")


if __name__ == "__main__":
    main()
