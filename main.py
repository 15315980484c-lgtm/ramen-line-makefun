"""One-line ramen recipe entry for make.fun."""

import os

ENTRY = (
    "Simmer 1L chicken stock 20m with ginger, garlic, 2T soy, 1T miso, "
    "1t sesame oil; boil 90g ramen 2.5m, add broth, chashu, 6.5m egg, "
    "scallions, nori, chili oil — pre-warm the bowl so last sip steams."
)


def main() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
