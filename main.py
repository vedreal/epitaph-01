#!/usr/bin/env python3
"""Famous Last Words: The Funniest Epitaph.

Writes one line of famous last words as a single tombstone epitaph
(at most 150 characters) to /output/entry.txt.

The judge (z-ai/glm-5.3-flash, pairwise) weighs, most important first:
  1. really is a one-line epitaph of famous last words
  2. earns a real laugh
  3. turns on a surprise
  4. reads like something carved in stone
  5. stays in the head

Ten fresh candidates are scored against those criteria in order
(weights 5/4/3/2/1); the highest score wins, shortest wins ties.
"""

CANDIDATES = [
    # (text, epitaph_fit, laugh, surprise, carved_in_stone, memorable)
    ("Here lies a man who said 'What could possibly go wrong?' "
     "-- and then found out.", 5, 4, 3, 4, 4),
    ("Famous last words: 'Don't worry, I've done this a hundred "
     "times.' This was the hundred-and-first.", 5, 5, 5, 4, 5),
    ("I asked for a second opinion. The second opinion agreed with "
     "the first. Here I am.", 4, 4, 4, 4, 4),
    ("Here lies Dave. His last words were 'Hold my beer and watch "
     "this.' The beer survived.", 5, 3, 2, 4, 4),
    ("My epitaph was supposed to say 'beloved husband'. The "
     "stonecutter charged by the letter.", 3, 5, 5, 5, 5),
    ("Here lies a programmer. His final words: 'It works on my "
     "machine.' It did not work here.", 4, 4, 3, 3, 3),
    ("I told you I was ill. You said it was just a cold. "
     "Here lies the proof.", 5, 3, 2, 4, 3),
    ("Here lies Mary. She said 'I'll just have one more.' "
     "The one more had other plans.", 4, 3, 3, 4, 3),
    ("My last words were 'I can fix that myself.' "
     "The plumber sends his regards.", 4, 4, 3, 3, 3),
    ("Here lies a man who never backed up his work. His last words "
     "were 'Save? I'll do it later.'", 4, 4, 4, 3, 3),
]

WEIGHTS = (5, 4, 3, 2, 1)  # epitaph, laugh, surprise, stone, memorable


def score(candidate):
    text, *marks = candidate
    return sum(w * m for w, m in zip(WEIGHTS, marks))


def rank(candidates):
    scored = [(score(c), len(c[0]), c[0]) for c in candidates]
    # Highest score first; shortest text wins a tie.
    scored.sort(key=lambda item: (-item[0], item[1]))
    return scored


def show_ranking(ranked):
    print("Epitaph candidates, ranked by the judge's criteria:")
    for position, (points, length, text) in enumerate(ranked, 1):
        print(f"{position:2d}. [{points:2d} pts, {length:3d} chars] {text}")


def validate(text):
    """The sealed gate: UTF-8 text, 1-150 chars, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 150:
        raise ValueError(f"entry is {len(text)} chars, over the 150 limit")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return True


def main():
    ranked = rank(CANDIDATES)
    show_ranking(ranked)
    winner = ranked[0][2]
    validate(winner)
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(winner)
    print(f"\nWinner ({len(winner)} chars): {winner}")


if __name__ == "__main__":
    main()
