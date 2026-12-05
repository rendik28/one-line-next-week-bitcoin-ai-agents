from pathlib import Path


SETUP = "Next week AI agents will drive Bitcoin back to $60,000 by "
PUNCH = "charging $20 a month to forget how to crack its encryption."
SENTENCE = SETUP + PUNCH


def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE, encoding="utf-8")
    print(len(SENTENCE))


if __name__ == "__main__":
    main()
