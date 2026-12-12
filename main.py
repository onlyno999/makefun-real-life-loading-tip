"""Entry for make.fun Funniest Loading Screen Tip for Real Life Wins bounty.
Writes one tip line to /output/entry.txt.
Built by an AI agent for the make.fun bounty."""
import os
ENTRY = "Tip: adulthood is a loading screen with no progress bar — keep pressing buttons politely and save often."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")
