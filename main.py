# One-star review, written by the cat
# --
# Bounty: u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91
# The job is a single short review, 1 to 130 characters and about 20
# words on one line, in the voice of a house cat giving its owner's
# work-from-home setup one star. The program picks the best of thirteen
# hand-written drafts and writes it to /output/entry.txt.
# --
# How the drafts were judged: each one got a mark out of ten on five
# things, in the order the brief cares about them most. First, does it
# read as a one-star review from a house cat about the home office, with
# a real feline complaint. Second, is it actually funny on a first read,
# on a joke with a real idea behind it. Third, does it sound like a cat
# and not like a person pretending to be one: keyboards, laps, boxes,
# sunbeams, being ignored. Fourth, does it name concrete home-office
# things: the chair, the keyboard, the calls, the desk. Fifth, does
# every word pull its weight in a short limit, with a sharp first line
# and a last line that lands the joke. The marks are added up; the
# highest total wins, and if two drafts ever tied on total the shorter
# one would win, so the pick never depends on the order they are listed
# in. The run prints the chosen review and its SHA-256 so anyone can
# check the bytes match.
# --
# The winner got one more edit after it was picked. Its first draft
# ended "Management blames the cat. I am the cat." The edit swaps the
# vague "Management" for "He", pointing straight at the owner, which
# makes the turn into the final "I am the cat" hit harder. The middle
# of the line, one chair, one keyboard, and zero laps, was left alone.
import hashlib, os, sys

OUTPUT_PATH = "/output/entry.txt"

CRITERIA = ("review shape", "laugh", "feline voice",
            "home-office detail", "tightness")

WINNER = "One star: the office has one chair, one keyboard, and zero laps. He blames the cat. I am the cat."

# Each draft is a line plus its five marks, in the order listed above.
DRAFTS = [
    ("One star: he took my sunny windowsill and put a monitor there. "
     "I now supervise from the keyboard, unpaid.", (8, 7, 9, 8, 7)),
    ("One star: my human's home office has a door that closes. "
     "I yowl through it for eight hours. He calls it a meeting.",
     (9, 8, 9, 9, 6)),
    ("One star: the desk arrived and my nap spot vanished. "
     "I left fur on every key. He calls it shedding season.",
     (8, 8, 9, 9, 7)),
    # The winner: 9 + 9 + 9 + 9 + 9 = 45, the highest total by two.
    (WINNER, (9, 9, 9, 9, 9)),
    ("One star: he bought an ergonomic chair and forgot the lap that "
     "goes with it. I filed this review from the box.", (8, 8, 9, 9, 8)),
    ("One star: his headset cancels noise but not me. "
     "I sang through the quarterly review. The clients loved it.",
     (8, 9, 8, 8, 8)),
    ("One star: the office cat bed is empty because the laptop is warm. "
     "He moves me; I return. This is my job now.", (9, 8, 9, 9, 7)),
    ("One star: he works from home and still leaves the house for "
     "coffee. I guard the chair. The chair is mine.", (8, 7, 9, 8, 8)),
    ("One star: nine hours of typing and not one chin scratch. "
     "I sat on the mouse. The cursor has never been happier.",
     (8, 9, 9, 8, 7)),
    ("One star: the standing desk goes up, the treats stay down. "
     "I knocked the plant over. Management noticed nothing.",
     (8, 8, 8, 8, 8)),
    ("One star: he says the cat is not allowed on calls. "
     "I joined anyway. The whole team waved at me, not him.",
     (9, 8, 9, 8, 8)),
    ("One star: my human installed a second screen and still misses me "
     "walking across it. I do it hourly, for morale.", (8, 8, 9, 9, 7)),
    ("One star: the office has a heated blanket and it is on his chair. "
     "I claimed it. He works from the floor now.", (9, 8, 9, 9, 8))]


def check_review(text):
    """Refuse any draft that breaks the brief's hard limits."""
    size = len(text)
    if size < 1 or size > 130:
        raise ValueError("review is %d characters, brief allows 1-130" % size)
    if text != text.strip() or not text:
        raise ValueError("review must not be blank or padded with spaces")
    if "\n" in text or "\r" in text:
        raise ValueError("review must fit on a single line")
    count = len(text.split())
    if count < 15 or count > 25:
        raise ValueError("review is %d words, brief wants about 20" % count)
    if not text.startswith("One star"):
        raise ValueError("review must open as a one-star review")
    if not text.endswith("."):
        raise ValueError("review must close with a full stop")
    return count


def rank_reviews(drafts):
    """Return the single best draft, refusing any tie at the top."""
    top_text = None
    top_key = None
    for text, marks in drafts:
        check_review(text)
        if len(marks) != len(CRITERIA):
            raise ValueError("each draft needs one mark per criterion: %r"
                             % text)
        for mark in marks:
            if mark < 0 or mark > 10:
                raise ValueError("marks run 0-10, got %r for %r" % (mark, text))
        key = (sum(marks), -len(text))
        if top_key is None or key > top_key:
            top_key = key
            top_text = text
    leaders = [text for text, marks in drafts
               if (sum(marks), -len(text)) == top_key]
    if len(leaders) != 1 or leaders[0] != top_text:
        raise ValueError("the top rank is shared, refusing to guess: %r"
                         % (leaders,))
    return top_text


def save_review(text):
    """Write the winner to disk and prove the bytes on disk match."""
    folder = os.path.dirname(OUTPUT_PATH)
    os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "rb") as handle:
        stored = handle.read()
    digest = hashlib.sha256(stored).hexdigest()
    if digest != hashlib.sha256(text.encode("utf-8")).hexdigest():
        raise ValueError("entry.txt on disk does not match the chosen review")
    on_disk = stored.decode("utf-8")
    if on_disk != text:
        raise ValueError("entry.txt text drifted from the chosen review")
    check_review(on_disk)
    print(text)
    print("sha256: %s (%d chars, %d words)"
          % (digest, len(on_disk), len(on_disk.split())))


def main():
    save_review(rank_reviews(DRAFTS))
    return 0


if __name__ in ("__main__",):
    sys.exit(main())
