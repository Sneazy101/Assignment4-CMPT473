"""Phase 2 adaptation: your improved generator.

TODO(students): implement generate().

Before changing anything, write down your hypothesis: which pipeline stage
or code your change should reach, and why the naive generator cannot. Then
make one targeted change and measure its effect with run-trials and covtrace.

You may reuse code from naive.py.
"""

from __future__ import annotations

import random

from sheetgen.grammar import (  # noqa: F401 (for your implementation)
    GRAMMAR,
    START,
    cheapest_expansions,
    is_nonterminal, highest_cost_expansions, percentile_cost_expansions,
)

def generate(rng: random.Random, *, max_depth: int = 20) -> str:
    """Returns one sheet. All randomness must come from `rng`."""
    #   raise NotImplementedError("Phase 2: implement your adapted generator")

    output: list[str] = []
    stack: list[tuple[str, int]] = [(START, 0)]

    while stack:
        symbol, depth = stack.pop()
        if not is_nonterminal(symbol):
            output.append(symbol)
            continue

        if depth < max_depth:
            if depth < 5:
                # options = percentile_cost_expansions(symbol, 50)
                # options = GRAMMAR[symbol]
                options = highest_cost_expansions(symbol)
                #options = highest_cost_expansions(symbol)
            else:
                options = GRAMMAR[symbol]
        else:
            options = cheapest_expansions(symbol)
            #print(options)
        expansion = rng.choice(options)

        for child in reversed(expansion):
            stack.append((child, depth + 1))

    return "".join(output)

# Using Highest Cost Expansion gives 47% Crash Rate - 2000 Corpus