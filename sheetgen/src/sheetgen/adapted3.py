"""Phase 2: a naive random-derivation generator.

TODO(students): implement generate(), following this rule exactly:

  * Start from START and repeatedly expand the leftmost remaining
    nonterminal until only text remains; join the text in order.
  * Depth: START has depth 0, and each symbol in an expansion has depth one
    more than the nonterminal it replaced.
  * A nonterminal shallower than max_depth: choose uniformly at random among
    all of its expansions in GRAMMAR.
  * A nonterminal at depth max_depth or deeper: choose uniformly at random
    among cheapest_expansions(symbol).

This always finishes. Grading checks that the sheets your generator writes
are distributed like those of this rule, so do not add weights, filters or
other knowledge of the language: improvements belong in adapted.py.

Hint: a stack of (symbol, depth) pairs, with each expansion pushed in
reverse order, expands the leftmost symbol first.
"""

from __future__ import annotations

import random

from sheetgen.grammar import (  # noqa: F401 (for your implementation)
    GRAMMAR,
    START,
    cheapest_expansions,
    is_nonterminal,
)

def derive(rng: random.Random, symbol: str, max_depth: int) -> str:
    """Expands one nonterminal to text, with the naive depth rule."""
    output: list[str] = []
    stack: list[tuple[str, int]] = [(symbol, 0)]
    while stack:
        current, depth = stack.pop()
        if not is_nonterminal(current):
            output.append(current)
            continue
        if depth < max_depth:
            expansion = rng.choice(GRAMMAR[current])
        else:
            expansion = rng.choice(cheapest_expansions(current))
        for child in reversed(expansion):
            stack.append((child, depth + 1))
    return "".join(output)


def generate(rng: random.Random, *, max_depth: int = 20) -> str:
    """Returns one sheet with 5 to 200 lines, each derived separately.

    All randomness must come from `rng`, so that a seed reproduces a corpus.
    """
    line_count = rng.randint(5, 200)
    lines = [derive(rng, "<line>", max_depth) for _ in range(line_count)]
    return "#sheet v1\n" + "".join(lines)
