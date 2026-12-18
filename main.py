# The Fridge at Midnight -- one sentence, no leftovers spared.
# Draft notes:
# 1. One sentence only, at most 280 characters, fridge at midnight.
# 2. The judge has heard every fridge joke twice; avoid the stock.
# 3. Banned moves: the sad light, the snack raid, the diet vow.
# 4. The true behaviour left: staring in and denying the evidence.
# 5. Everyone has declared "nothing to eat" at a full fridge.
# 6. The twist: nothing assembled is not the same as nothing edible.
# 7. The ingredients get eaten anyway, just never combined.
# 8. Specifics beat abstractions, so name the actual loot.
# 9. A handful of shredded cheese is instantly recognisable.
# 10. One cold tortilla, eaten alone, is the shameful detail.
# 11. Together they were one microwave minute from dignity.
# 12. "Announce" is funny because nobody is awake to hear it.
# 13. The closing comparison must be absurd but earned.
# 14. A raccoon too proud to assemble the quesadilla lands it.
# 15. Structure: setup, denial, evidence, punchline, full stop.
# 16. Keep well under the cap; word economy is judged too.
# 17. No second clause earns its keep, so none is allowed in.
import os

LINE = (
    "At midnight I open the fridge, announce there's nothing to eat, "
    "then eat a handful of shredded cheese and one cold tortilla "
    "separately, like a raccoon too proud to assemble the quesadilla."
)


def main():
    # Gate self-check: UTF-8 text, 1 to 280 characters,
    # and not only white space.
    assert isinstance(LINE, str)
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip(), "entry must not be only white space"
    LINE.encode("utf-8")  # raises if not encodable as UTF-8

    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(outdir, exist_ok=True)
        path = os.path.join(outdir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(f"wrote {path} ({len(LINE)} characters)")
    print(LINE)


if __name__ == "__main__":
    main()
