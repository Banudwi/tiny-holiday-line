"""Reply-All Amnesty Day — make.fun tiny-holiday one-liner.

Draft candidates considered:
A. Unsave Day: delete the "someday" recipe folder kept since
   2019 and text your sister "I'm not saving it anymore," then
   cook it tonight.
B. Reply-All Amnesty Day: tell Dad you've read every forwarded
   email since 2018, delete them all, and call him instead.
C. Last Screenshot Day: send Mum the recipe screenshot from
   2021 with "making it tonight," then delete the whole album.

Draft gate (batch16/17/18 lessons): long duration from a named
relationship (Dad's forwards since 2018), words actually spoken
in the scene (the quoted confession), and an irreversible act
done today (deleting the whole backlog). Candidate B is chosen:
crisp memorable name, doable before lunch, charm without
greeting-card filler. Not the first stock idea (a generic
"be kind / drink water" day); turn lands in the final clause.
"""

import os

ENTRY = (
    "Reply-All Amnesty Day: tell Dad, 'I've read every forward "
    "since 2018,' then delete all 400 before lunch and call "
    "him instead."
)


def validate_entry(entry, max_chars):
    """Check the bounty gate: one line, 1..max_chars characters."""
    if not 1 <= len(entry) <= max_chars:
        raise ValueError(f"entry length {len(entry)} outside 1..{max_chars}")
    if "\n" in entry:
        raise ValueError("entry must be one line")


def main():
    validate_entry(ENTRY, 140)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, gate 1-140)")


if __name__ == "__main__":
    main()
