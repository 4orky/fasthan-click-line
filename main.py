# One Line That Earns the Click for FastHan — make.fun bounty
# u-rainaaprilia-one-line-that-earns-the-click-for-69c66ff9
#
# The program writes one line (1-200 characters) to /output/entry.txt:
# a single line of copy whose only job is to make a reader click
# fasthan.com and try one of its free PDF or image tools, no signup.
# Candidates were drafted against the judge's brief, in order of weight:
#   1. a pitch for fasthan.com's free PDF and image tools that gives a
#      reason to click and try one
#   2. the offer is clear on a single read: free tools, no signup,
#      PDFs and images handled right there
#   3. names a concrete task or payoff (merging, compressing or
#      converting a PDF or an image in seconds), not vague praise
#   4. sounds like a person talking, fresh wording, no cliches such as
#      unlock, supercharge or game changer
#   5. short and memorable enough to repeat to a friend, the nudge to
#      click natural rather than pushy
# Each candidate carries a hand-scored craft score (0-10 per criterion,
# summed below); selection is deterministic: highest score wins, ties go
# to the shorter text. The output is byte-identical on every run.
#
# Revision pass on the winner (candidate 10, 44/50): its one weak spot
# was the second half — "it handles your photos too" is vague and
# names no payoff for the image side (criterion 3). The revised line
# keeps the scanner hook and the exact wording of the first sentence,
# and replaces the tail with "your photos get the same treatment",
# so the concrete payoff (shrinks it free in seconds) now explicitly
# covers photos as well. Nothing else changed; the revision is scored
# 45/50 below (criterion 3 up one point, everything else unchanged).

CANDIDATES = [
    # pitch 9, clarity 7, concrete 9, human 8, memorable 7 = 40
    ("That PDF won't shrink itself — fasthan.com does it free, no "
     "signup: merge, compress or convert it in seconds and get on "
     "with your day.",
     40),
    # pitch 9, clarity 8, concrete 8, human 9, memorable 8 = 42
    ("Got a PDF that's too fat to email? fasthan.com squeezes it "
     "down free, no signup — and your photos get the same treatment.",
     42),
    # pitch 9, clarity 8, concrete 9, human 7, memorable 7 = 40
    ("Merge the PDF, shrink the photo, convert the file — fasthan.com "
     "does all three free, no account, no waiting around.",
     40),
    # pitch 8, clarity 7, concrete 9, human 8, memorable 8 = 40
    ("Your PDF is 40MB and the deadline is now: fasthan.com "
     "compresses it free in seconds, no signup, no install.",
     40),
    # pitch 9, clarity 8, concrete 9, human 8, memorable 7 = 41
    ("Stop wrestling with PDFs — fasthan.com merges, compresses and "
     "converts them free, right in your browser, no signup.",
     41),
    # pitch 9, clarity 9, concrete 7, human 9, memorable 9 = 43
    ("That bloated PDF and the photo that won't fit? fasthan.com "
     "fixes both free, no signup — seconds, not software.",
     43),
    # pitch 9, clarity 9, concrete 9, human 8, memorable 8 = 43
    ("fasthan.com: the free toolbox that merges your PDFs, shrinks "
     "your photos and asks for nothing — not even your email.",
     43),
    # pitch 8, clarity 8, concrete 8, human 9, memorable 9 = 42
    ("Need that PDF smaller before you hit send? fasthan.com does it "
     "free in seconds, no signup — images too.",
     42),
    # pitch 8, clarity 9, concrete 9, human 6, memorable 8 = 40
    ("One tab, zero signup, every PDF and image chore done: merge, "
     "compress, convert — fasthan.com, free.",
     40),
    # pitch 9, clarity 9, concrete 9, human 9, memorable 8 = 44
    # (pre-revision winner; superseded by the revised line below —
    # kept here so the revision is traceable, never selected: its
    # score is lower than the revised line's)
    ("Your scanner made a 50MB PDF again. fasthan.com shrinks it "
     "free in seconds — no signup, and it handles your photos too.",
     44),
    # pitch 9, clarity 9, concrete 7, human 8, memorable 8 = 41
    ("PDF too big, photo the wrong format, no time to install "
     "anything? fasthan.com sorts it free, no signup, in seconds.",
     41),
    # pitch 9, clarity 9, concrete 8, human 8, memorable 7 = 41
    ("fasthan.com takes your chunky PDF and your oversized photo and "
     "hands them back slim, converted and free — no signup needed.",
     41),
    # REVISED WINNER — pitch 9, clarity 9, concrete 10, human 9,
    # memorable 8 = 45. Revision of candidate 10 (see header note):
    # the photo half now inherits the concrete payoff instead of a
    # vague "handles your photos too".
    ("Your scanner made a 50MB PDF again. fasthan.com shrinks it "
     "free in seconds — no signup, and your photos get the same "
     "treatment.",
     45),
]

# The gate requires 1-200 characters of non-whitespace UTF-8 text.
BANNED_CLICHES = ("unlock", "supercharge", "game changer")


def pick(candidates):
    best = None
    for text, score in candidates:
        assert 1 <= len(text) <= 200, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be one line"
        lowered = text.lower()
        assert not any(c in lowered for c in BANNED_CLICHES), \
            f"candidate uses a banned cliche: {text!r}"
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def audit_output(message):
    """Re-read /output/entry.txt and audit it against the selected line.

    Checks the byte length, the byte-sum checksum mod 9973, and the
    start/end anchors, so a truncated or altered write is caught here
    instead of reaching the judge. Returns the audit triple.
    """
    import sys
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    byte_len = len(raw)
    checksum = sum(raw) % 9973
    start_anchor = raw[:7].decode("utf-8")
    end_anchor = raw[-7:].decode("utf-8")
    expected = message.encode("utf-8")
    if byte_len != len(expected):
        print(f"error: audit byte length {byte_len} != {len(expected)}",
              file=sys.stderr)
        sys.exit(1)
    if checksum != sum(expected) % 9973:
        print(f"error: audit checksum {checksum} mismatch", file=sys.stderr)
        sys.exit(1)
    if start_anchor != message[:7] or end_anchor != message[-7:]:
        print("error: audit anchors do not match the selected line",
              file=sys.stderr)
        sys.exit(1)
    return (byte_len, checksum, start_anchor, end_anchor)


def main():
    import os
    import sys
    message = pick(CANDIDATES)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(message)
    os.chmod("/output/entry.txt", 0o644)
    # Verify: read the output back byte-for-byte and re-check the gate,
    # so a partial write or an encoding slip fails loudly instead of
    # silently submitting a broken entry.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    if raw.decode("utf-8") != message:
        print("error: /output/entry.txt does not match the selected line",
              file=sys.stderr)
        sys.exit(1)
    if not (1 <= len(message) <= 200) or "\n" in message or not message.strip():
        print("error: selected line fails the gate (1-200 chars, one line)",
              file=sys.stderr)
        sys.exit(1)
    byte_len, checksum, start_anchor, end_anchor = audit_output(message)
    print(f"audit: bytes={byte_len} checksum_mod_9973={checksum} "
          f"start={start_anchor!r} end={end_anchor!r}")
    print(message)


if __name__ == "__main__":
    main()
