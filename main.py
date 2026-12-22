"""Write the gift-tag entry to /output/entry.txt."""

import os

TAG = (
    "To: Grandpa. From: your dentures. We bit Santa. "
    "He left these slippers instead. Merry Christmas!"
)


def main() -> None:
    if not 1 <= len(TAG) <= 120:
        raise ValueError(f"gift tag must be 1-120 characters, got {len(TAG)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TAG)


if __name__ == "__main__":
    main()
