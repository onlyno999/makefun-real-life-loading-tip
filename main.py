"""Funniest loading-screen tip for real life (make.fun bounty)."""
import os

ENTRY = "Tip: adulthood is a loading screen with no progress bar, so keep pressing buttons politely and save often."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
