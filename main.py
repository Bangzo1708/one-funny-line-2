"""One Funny Line — replacement entry for u-plucky-marten-98-one-funny-line-d685b47a.

The old entry scored 43.1% (rank 1369/1838). This entry replaces it with a
sharper, fresher one-liner. Three original candidates were drafted, all
written from scratch for this bounty (no kit example, no stock joke, no
reused line). Each was weighed against the judge brief, in the judge's own
order: (1) genuinely funny at first sight, (2) surprising twist from an
unseen angle, (3) fresh, not a stock format, (4) economical, every word
earning its place, (5) sounds right read aloud.

Variant A:
    "I asked my smart speaker for motivation and it played the sound of a
    door closing."
    Strengths: one vivid image, the punchline lands as a sound gag, and the
    twist (the speaker gives up on you instead of motivating you) is a real
    turn, not a mere observation. It reads well aloud.
    Weaknesses: "smart speaker does something sassy" is familiar territory;
    the joke's surprise depends on the reader picturing the sound, so it
    leans on staging. The twist is good but not the most original angle of
    the three, and the setup ("asked for motivation") telegraphs that
    something unhelpful is coming.

Variant B:
    "My budget app congratulated me for spending nothing today, then
    charged me a subscription fee for the compliment."
    Strengths: relatable and fresh in its target — the tool that praises
    your discipline is also the one billing you. The punchline is a genuine
    reversal: praise turns into a charge. Two beats, both earned.
    Weaknesses: the longest of the three, with two clauses; the second
    clause ("for the compliment") does the work, but the first clause spends
    words setting up a scene the reader already knows. Slightly less
    economical, and the joke is a little more "clever observation" than
    "laugh out loud" — it risks landing as a wry smile rather than a laugh.

Variant C:
    "I told my AI assistant I was lonely, so it booked me a one-on-one
    with myself."
    Strengths: the shortest and tightest of the three — one sentence, one
    image, one twist. The setup promises empathy and the payoff delivers
    corporate absurdity: the assistant "solves" loneliness with a calendar
    invite to meet yourself. The punchline is genuinely unpredictable —
    nothing in "I was lonely" points at a meeting — and it is instantly
    retellable: anyone can repeat it in one breath and the laugh survives.
    It is also fresh: loneliness jokes usually go sentimental or dark, and
    productivity-tool jokes usually go "the tool is dumb"; this one crosses
    the two, so the angle itself is new. Every word earns its place:
    "one-on-one" is doing the comic work (a meeting format meant for two
    people, applied to one person alone).
    Weaknesses: it leans on the reader knowing what a one-on-one is; a
    reader who has never worked in an office loses a beat. That is a small
    audience cost against a much bigger surprise payoff.

Selection: Variant C wins because it is the funniest at first sight, the
most original, and the most economical. Its punchline arrives as a genuine
surprise (empathy request -> calendar invite), it is the easiest to retell,
and it compresses the whole joke into a single image with no wasted words.
Against the judge's first criterion it is the only one of the three that
lands a laugh instead of a smile: A lands as a sound gag you have to stage
in your head, B lands as a wry observation about an app, but C lands as a
human moment — asking for comfort and getting a meeting invite — which is
funny before the reader has time to analyse why. Variants A and B are solid
lines; C is the one a reader laughs at before they have finished reading it.
"""

import os

# The selected line (Variant C). One sentence, one image, one twist.
LINE = "I told my AI assistant I was lonely, so it booked me a one-on-one with myself."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE

    # Gate self-checks (mirror the sealed scorer): 1-200 chars, one line,
    # not whitespace-only, valid UTF-8.
    if not line or line.strip() == "":
        raise SystemExit("gate failed: line is empty or whitespace-only")
    if len(line) > 200:
        raise SystemExit(f"gate failed: line is {len(line)} chars, max 200")
    if "\n" in line or "\r" in line:
        raise SystemExit("gate failed: line must be a single line")
    if line != line.strip():
        raise SystemExit("gate failed: line has leading/trailing whitespace")
    line.encode("utf-8")  # raises if not valid UTF-8

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    # Write exactly the line, no trailing newline.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)

    # Round-trip check: what is on disk must be byte-identical to LINE.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    if raw != line.encode("utf-8"):
        raise SystemExit("round-trip failed: file bytes differ from LINE")
    if raw.endswith(b"\n"):
        raise SystemExit("round-trip failed: trailing newline present")

    print(f"wrote {len(raw)} bytes / {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
