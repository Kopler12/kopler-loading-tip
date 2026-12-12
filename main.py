"""Write one loading screen tip for real life to /output/entry.txt."""

import os

TIP = (
    "Tip: The laundry chair isn't furniture; it's a save point "
    "for clothes too clean to wash and too dirty to wear."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TIP + "\n")


if __name__ == "__main__":
    main()
