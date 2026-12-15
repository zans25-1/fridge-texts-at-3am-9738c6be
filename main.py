"""The Fridge Texts at 3AM - one deterministic line.

Candidates considered (rubric: specific scene / one twist / plausible
fridge-text voice / funny on first read / not a cliche, each /5):
1. raccoon-with-a-mortgage cheese + chicken  4/5/4/5/4 = 22  <- winner
2. leftovers formed a union                  4/3/4/4/3 = 18
3. opened 4 times, pickles take it personally 5/4/5/4/4 = 22 (tighter, safer)
4. expired yogurt / milk auditioning as cheese 4/3/4/3/2 = 16 (cliche)
5. whispering 'just one bite' to the cake    5/4/5/4/4 = 22 (sweet, less laugh)
Winner #1: the mortgage-raccoon image is the only one that earns a real
laugh on first read, the shredded-cheese-in-the-light scene is instantly
recognisable, and the unexplained chicken gives a second beat without
explaining the joke.
"""
import os

LINE = (
    "3:04am. You're standing in my light eating shredded cheese like "
    "a raccoon with a mortgage. We need to talk about the chicken."
)


def main() -> None:
    # Gate self-check: 1-160 UTF-8 chars, not only whitespace, one line.
    assert 1 <= len(LINE) <= 160 and LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
