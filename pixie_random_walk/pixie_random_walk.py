"""Algorithm 2 in Pixie (Eksombatchai et al., section 3.1, p. 4)."""

import random
from collections import Counter

from sample_graph import BOARDS, BOARD_FEATURES, PIN_FEATURES, build_pin_index

QUERY = "Iced latte"
USER = ("en", "coffee")
ALPHA = 0.4
N = 1000
N_P = 5
N_V = 30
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


def personalized_neighbor(neighbors, features, user, rng):
    """Weight each possible move by the destination's match to this user."""
    language, topic = user
    weights = []
    for neighbor in neighbors:
        neighbor_language, neighbor_topic = features[neighbor]
        weight = 1
        if neighbor_language == language:
            weight += 3
        if neighbor_topic == topic:
            weight += 2
        weights.append(weight)
    return rng.choices(neighbors, weights=weights, k=1)[0]


def pixie_random_walk(query, pin_boards, boards, user, alpha, n, n_p, n_v, rng):
    """Return V after reaching the step target or the early stopping condition."""
    if query not in pin_boards:
        raise ValueError(f"Unknown query Pin: {query}")
    if n < 1 or n_p < 0 or n_v < 1:
        raise ValueError("Use N >= 1, n_p >= 0 and n_v >= 1.")

    visits = Counter()
    total_steps = 0
    high_visited = 0
    while True:
        pin = query
        length = sample_walk_length(alpha, rng)
        for _ in range(length):
            board = personalized_neighbor(pin_boards[pin], BOARD_FEATURES, user, rng)
            pin = personalized_neighbor(boards[board], PIN_FEATURES, user, rng)
            visits[pin] += 1
            if visits[pin] == n_v:  # Count each qualifying Pin exactly once.
                high_visited += 1

        total_steps += length
        # Algorithm 2, line 13 uses strict > and checks after a whole walk.
        if total_steps >= n or high_visited > n_p:
            return visits


def recommendations(visits, query, top_k):
    candidates = [pin for pin in visits if pin != query]
    return sorted(candidates, key=lambda pin: (-visits[pin], pin))[:top_k]


def main():
    pin_boards = build_pin_index(BOARDS)
    visits = pixie_random_walk(
        QUERY, pin_boards, BOARDS, USER, ALPHA, N, N_P, N_V, random.Random(SEED)
    )
    steps = sum(visits.values())
    qualified = sum(count >= N_V for count in visits.values())
    reason = "early stop" if steps < N else "step target reached"
    print(f"Query: {QUERY} | Preferences: {USER[0]}, {USER[1]}")
    print(f"Target: {N} | Steps taken: {steps} ({reason})")
    print(f"Pins with at least {N_V} visits: {qualified}")
    print("Rank  Pin                   Visits")
    for rank, pin in enumerate(recommendations(visits, QUERY, TOP_K), 1):
        print(f"{rank:>4}  {pin:<21} {visits[pin]:>6}")


if __name__ == "__main__":
    main()
