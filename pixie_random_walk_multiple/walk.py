"""Local implementation of Algorithm 2, called once per query by Algorithm 3."""

from collections import Counter

from sample_graph import BOARD_FEATURES, PIN_FEATURES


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
