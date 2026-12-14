import os

EXCUSE = (
    "Sorry. I did it, deleted the wrong version at 6:03, and spent the "
    "evening recreating work I can no longer prove was better."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
