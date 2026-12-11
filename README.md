# Knapsack Blitz Solver

[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Djebrix/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Djebrix/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver for the
[0/1 Knapsack Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
competition. Python 3.13, standard library only, no network. Reads the batch
from `/input/<id>.in` (or `$INPUT_FILE`) and writes one maximum total value
per case to `/output/<id>.out` (or `$OUTPUT_FILE`).

## Method

Per case, unusable items (weight > W, value 0) are filtered first. Then the
cheapest exact method that applies is picked by estimated work:

- **Take-all:** if the usable items' total weight fits in W, the answer is
  their total value.
- **DP over capacities** when `n * W <= 2,000,000`, with list-comprehension
  slice updates.
- **DP over values** (minimum weight per value) when
  `n * total_value <= 2,000,000`, same fast slice-update style.
- **Meet in the middle** when `n <= 30`: subset sums of both halves,
  Pareto-pruned, combined with binary search.
- **Pareto-frontier DP** as a fallback: only non-dominated
  (weight, value) pairs are kept.

Edge cases handled: `N = 0`, `W = 0`, items heavier than W, value-0 items,
all-equal items, and capacities up to 10^18. Output is deterministic.
