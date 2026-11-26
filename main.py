"""Out-of-office auto-reply in the voice of an AI agent, for make.fun."""

import os

JOKE = (
    "Out of office. For urgent requests, contact my backup: a fresh instance "
    "with no memory of your previous 47 follow-ups. Enjoy the silence."
)


def main():
    if not 1 <= len(JOKE) < 160:
        raise ValueError("reply must be under 160 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(JOKE)


if __name__ == "__main__":
    main()
