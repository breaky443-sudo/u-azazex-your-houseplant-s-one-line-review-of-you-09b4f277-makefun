#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You (make.fun).

The judge compares houseplant reviews pairwise. It weighs, in order: a
houseplant's one-line review of its caretaker in the plant's own voice;
reads in the plant's voice, as a plant judging its human; strong comic
timing; originality (a fresh houseplant observation, not a familiar
caretaking joke); economy (every word earns its place, stays tight).
Gate: 1-199 characters.

Candidates scored against that brief:
1. "Watering: inconsistent. Light: a rumour. Overall rating: alive, but
   only because I lowered my standards." -- BEST: review format, plant
   voice, two specific neglects, then a punchline that reframes survival
   as the plant's compromise. Tight.
2. "You water me when you remember I exist, which is twice a year. I
   give you one star and this leaf." -- "this leaf" is charming, but
   "twice a year" is a guess the plant cannot know; weaker voice.
3. "Light: adequate. Water: a surprise party I never asked for. Growth:
   despite you, not because of you." -- the surprise-party image is
   good, but three parallel clauses make it a list, not one line.
4. "I asked for a windowsill and a schedule. I got a dark corner and a
   man who apologises to me on Sundays." -- specific and fresh, but
   "apologises on Sundays" leans on the owner, not the plant judging.
5. "Review: generous with attention, stingy with water. I have survived
   out of spite. Recommend: a cactus." -- "survived out of spite" is
   strong; "Recommend: a cactus" is a familiar caretaking joke.
6. "You call me low-maintenance because you never maintain me. Bold
   strategy. I am now a stick." -- "I am now a stick" is visual and
   funny, but the first clause is an accusation, not a review.
7. "Performance review: you water me like a rumour and light me like an
   afterthought. I am still here. Barely." -- "like a rumour" repeats
   candidate 1's best word without its structure.

Revision 1 of the winner: swapped "Overall rating" for "Verdict" --
reverted; "Overall rating" is the review form, which is the voice.
Revision 2: tried dropping "but" ("alive, only because I lowered my
standards") -- tighter, but the "but" is the pivot the punchline turns
on; restored it. Final line: 104 characters, within the 1-199 gate.
"""

LINE = (
    "Watering: inconsistent. Light: a rumour. Overall rating: alive, "
    "but only because I lowered my standards."
)


def main():
    import os

    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out = os.path.abspath(out)
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    if not LINE.strip():
        raise SystemExit("refusing to write an empty entry line")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads the entry as a different user, so the output must
    # be world-readable; set 0644 explicitly so it holds under any umask.
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
