# One-Star Review, Written by the Cat — make.fun bounty
# u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91
#
# The program writes one short text (1-130 characters, roughly 20 words,
# single line) to /output/entry.txt: a one-star review of the owner's
# work-from-home setup, written in the voice of the house cat.
#
# Thirteen candidates were written out by hand and marked 0-10 on each of
# the judge brief's five measures, in the judge's own order of weight:
#   1. reads as a one-star review from a house cat about its owner's
#      work-from-home setup, with a clear feline grievance
#   2. genuinely funny on a first read, built on a real comic idea
#   3. unmistakably feline voice: keyboards, boxes, laps, feeding times,
#      being ignored
#   4. concrete home-office detail: the chair, the video calls, the
#      keyboard, the desk
#   5. every word earns its place inside the short word limit, with a
#      sharp opening line and a closing line that lands the joke
# Selection is deterministic: highest total wins, ties go to the shorter
# text, so the result never depends on ordering. The output is
# byte-identical on every run.
#
# The front-runner went through one more edit. The first draft read
# "One star: the office has one chair, one keyboard, and zero laps.
# Management blames the cat. I am the cat." The revision swaps the
# abstract "Management" for "He", naming the owner directly and tightening
# the turn into the reveal "I am the cat". The observation itself — one
# chair, one keyboard, and zero laps — is untouched.
import hashlib
import pathlib

TARGET = pathlib.Path("/output/entry.txt")

CANDIDATES = [
    # review 8, laugh 8, feline 8, detail 8, tight 6 = 38
    ("One star: he moved my sunbeam for a standing desk and sat in my "
     "chair nine hours. I filed a complaint with the dog.",
     (8, 8, 8, 8, 6)),
    # review 9, laugh 8, feline 9, detail 8, tight 7 = 41
    ("One star: my human works from home yet is somehow never available. "
     "I sit on his keyboard; he calls it a typo.",
     (9, 8, 9, 8, 7)),
    # review 8, laugh 7, feline 9, detail 9, tight 7 = 40
    ("One star: he installed a standing desk in my sunbeam and calls the "
     "laptop his office. The keyboard was my bed first.",
     (8, 7, 9, 9, 7)),
    # review 9, laugh 9, feline 9, detail 9, tight 9 = 45  <- winner
    ("One star: the office has one chair, one keyboard, and zero laps. "
     "He blames the cat. I am the cat.",
     (9, 9, 9, 9, 9)),
    # review 8, laugh 8, feline 9, detail 8, tight 8 = 41
    ("One star: I nap on his warm laptop; he wakes me for video calls "
     "and calls me a distraction. I am staff.",
     (8, 8, 9, 8, 8)),
    # review 8, laugh 8, feline 10, detail 9, tight 8 = 43
    ("One star: his chair spins and reclines but holds no cat. He sits "
     "in it. I sit in the box. The box wins.",
     (8, 8, 10, 9, 8)),
    # review 9, laugh 8, feline 9, detail 9, tight 8 = 43
    ("One star: he works from home yet ignores me. I crossed his video "
     "call; he apologized to strangers for my existence.",
     (9, 8, 9, 9, 8)),
    # review 9, laugh 8, feline 9, detail 9, tight 8 = 43
    ("One star: he bought a second monitor and still cannot see me on "
     "the keyboard. I now bill him in treats.",
     (9, 8, 9, 9, 8)),
    # review 9, laugh 9, feline 8, detail 8, tight 9 = 43
    ("One star: he filled my sunbeam with a desk and nine hours of "
     "meetings. I wrote to the landlord. I am the landlord.",
     (9, 9, 8, 8, 9)),
    # review 8, laugh 9, feline 8, detail 9, tight 8 = 42
    ("One star: the office promised naps and sunbeams. Delivered: a "
     "keyboard, a camera, and a man telling a cat she's on mute.",
     (8, 9, 8, 9, 8)),
    # review 9, laugh 8, feline 9, detail 9, tight 7 = 42
    ("One star: I claimed the keyboard first. He types around me and "
     "calls it his job. My paws did half the work.",
     (9, 8, 9, 9, 7)),
    # review 8, laugh 8, feline 9, detail 8, tight 8 = 41
    ("One star: his quick call lasted four hours. I ate his lunch, sat "
     "on his keyboard, and he thanked the Wi-Fi, not me.",
     (8, 8, 9, 8, 8)),
    # review 9, laugh 9, feline 8, detail 9, tight 9 = 44
    ("One star: the chair is heated, the desk is mine, the meetings "
     "never end. He calls this working. I call it squatting.",
     (9, 9, 8, 9, 9)),
]


def refuse_bad(line):
    sized = len(line)
    if sized < 1 or sized > 130:
        raise ValueError("line breaks the 130-character gate at " + str(sized))
    if not line.strip():
        raise ValueError("line is empty after trimming")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay on one row")
    words = len(line.split())
    if words < 15 or words > 25:
        raise ValueError("line breaks the roughly-20-word brief at "
                         + str(words) + " words")
    if not line.startswith("One star"):
        raise ValueError("line must read as a one-star review: " + repr(line))
    if not line.endswith("."):
        raise ValueError("line must end on its punchline: " + repr(line))
    return None


def choose_best(entries):
    best_line = None
    best_rank = None
    for line, marks in entries:
        refuse_bad(line)
        if len(marks) != 5:
            raise ValueError("each line needs five marks, one per brief "
                             "criterion: " + repr(line))
        if any(mark < 0 or mark > 10 for mark in marks):
            raise ValueError("marks must sit between 0 and 10: " + repr(line))
        total = sum(marks)
        rank = (total, -len(line))
        if best_rank is None or rank > best_rank:
            best_rank = rank
            best_line = line
    return best_line


def store_winner(line):
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(line, encoding="utf-8")
    saved = TARGET.read_bytes()
    digest = hashlib.sha256(saved).hexdigest()
    wanted = hashlib.sha256(line.encode("utf-8")).hexdigest()
    if digest != wanted:
        raise ValueError("entry.txt bytes drifted from the chosen line")
    decoded = saved.decode("utf-8")
    if decoded != line:
        raise ValueError("entry.txt text drifted from the chosen line")
    if len(decoded) < 1 or len(decoded) > 130:
        raise ValueError("entry.txt slipped outside its gate")
    if decoded.find("\n") >= 0:
        raise ValueError("entry.txt must hold a single row")
    if not (15 <= len(decoded.split()) <= 25):
        raise ValueError("entry.txt broke the roughly-20-word brief")
    print(line)
    print("sha256: " + digest + " (" + str(len(decoded)) + " chars, "
          + str(len(decoded.split())) + " words)")


if __name__ == "__main__":
    store_winner(choose_best(CANDIDATES))
