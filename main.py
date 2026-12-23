# Mosquito 3 A.M. One Line — for make.fun's mosquito bounty.
# The joke: the mosquito reviews its victim like a restaurant it
# deliberately hunted down in the dark.
import os

LINE = (
    "3:07 a.m., I dodged your bedroom fan to bite your left earlobe "
    "— five stars, would whine again."
)


def main() -> None:
    # Gate guard: exactly one line, at most 100 characters, and it must
    # name the time, the place in the room, and where the bite landed.
    assert "\n" not in LINE and 1 <= len(LINE) <= 100, len(LINE)
    for required in ("3:07 a.m.", "bedroom fan", "left earlobe"):
        assert required in LINE, required
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
