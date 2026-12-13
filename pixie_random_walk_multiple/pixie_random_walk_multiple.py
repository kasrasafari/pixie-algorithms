"""Algorithm 3 in Pixie (Eksombatchai et al., section 3.1, pp. 4-5)."""

import math
import random
from collections import Counter

from sample_graph import BOARDS, build_pin_index
from walk import pixie_random_walk

QUERY_WEIGHTS = {"Iced latte": 1.2, "Cinnamon roll": 1.0, "Blueberry muffin": 0.7}
USER = ("en", "baking")
ALPHA = 0.4
N = 1200
N_P = 5
N_V = 40
SEED = 42
TOP_K = 5


def allocate_steps(query_weights, pin_boards, n):
    """Apply equations 1 and 2, then round each query's target separately."""
    if not query_weights or n < 1:
        raise ValueError("Provide at least one query and a positive N.")

    max_degree = max(len(boards) for boards in pin_boards.values())
    scales = {}
    for query, weight in query_weights.items():
        if query not in pin_boards:
            raise ValueError(f"Unknown query Pin: {query}")
        if not math.isfinite(weight) or weight < 0:
            raise ValueError("Weights must be finite and nonnegative.")
        degree = len(pin_boards[query])
        scales[query] = degree * (max_degree - math.log(degree))

    # Equation 2 uses the sum of the scales alone in the denominator.
    total_scale = sum(scales.values())
    targets = {}
    for query, weight in query_weights.items():
        target = weight * n * scales[query] / total_scale
        targets[query] = round(target)
    return targets


def multi_hit_booster(visits_by_query):
    """Equation 3. Missing entries in a sparse counter contribute zero."""
    root_sums = Counter()
    for visits in visits_by_query.values():
        for pin, count in visits.items():
            root_sums[pin] += math.sqrt(count)
    return {pin: root_sum ** 2 for pin, root_sum in root_sums.items()}


def pixie_random_walk_multiple(query_weights, boards, user, alpha, n, n_p, n_v, seed):
    """Return scores plus the per-query counters and targets for inspection."""
    pin_boards = build_pin_index(boards)
    targets = allocate_steps(query_weights, pin_boards, n)
    visits_by_query = {}
    for query, target in targets.items():
        if target == 0:
            visits_by_query[query] = Counter()
            continue
        # A query's random sequence is independent of when other walks stop.
        rng = random.Random(f"{seed}:{query}")
        visits_by_query[query] = pixie_random_walk(
            query, pin_boards, boards, user, alpha, target, n_p, n_v, rng
        )

    scores = multi_hit_booster(visits_by_query)
    return scores, visits_by_query, targets


def recommendations(scores, queries, top_k):
    candidates = [pin for pin in scores if pin not in queries]
    return sorted(candidates, key=lambda pin: (-scores[pin], pin))[:top_k]


def main():
    scores, counts, targets = pixie_random_walk_multiple(
        QUERY_WEIGHTS, BOARDS, USER, ALPHA, N, N_P, N_V, SEED
    )
    print(f"Preferences: {USER[0]}, {USER[1]} | N = {N}")
    print("ID  Query                 Weight  Target  Steps  Stop")
    for i, (query, weight) in enumerate(QUERY_WEIGHTS.items(), 1):
        steps = sum(counts[query].values())
        reason = "early" if steps < targets[query] else "target"
        if targets[query] == 0:
            reason = "skipped"
        print(f"Q{i}  {query:<20} {weight:>7g} {targets[query]:>7} {steps:>6}  {reason}")

    columns = "".join(f"  Q{i:<4}" for i in range(1, len(counts) + 1))
    print(f"\nRank  Pin                 {columns}     Score")
    for rank, pin in enumerate(recommendations(scores, QUERY_WEIGHTS, TOP_K), 1):
        hits = "".join(f"{visits[pin]:>5}  " for visits in counts.values())
        print(f"{rank:>4}  {pin:<20}{hits}{scores[pin]:>10.2f}")


if __name__ == "__main__":
    main()
