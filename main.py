"""A one-line excuse for the boss, starring a cat who will not move."""

# The scene in beats: meeting missed, warm shoes claimed, stare unbroken.
BEATS = [
    "Sorry I'm late for the meeting, boss",
    "my cat sat on both my warm shoes",
    "is purring like an engine",
    "and stared me down without blinking when I reached for them",
]


def excuse():
    opening, *rest = BEATS
    return opening + ": " + ", ".join(rest) + "."


def main():
    line = excuse()
    assert "\n" not in line and len(line) < 160, len(line)
    print(line)


if __name__ == "__main__":
    main()
