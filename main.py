import os

# Your Wallet's One-Line Yelp Review of Your Spending.
# Final line: the wallet reviews the round-up saver who splurges on a
# keyboard. Uses the round-up savings detail only a wallet would know,
# names the $90 purchase, and ends on the image of two-finger typing.
# Warm dig, no theme stated. 128 chars.
LINE = "One star. He rounds up every coffee to 'save the change,' then spends $90 on a mechanical keyboard he types on with two fingers."

def main():
    # The gate requires 1 to 199 characters, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line must be 1-199 chars, got {len(text)}"
    assert "\n" not in text, "line must be a single line"
    out_path = "/output/entry.txt"
    # For local testing, fall back to ./output/entry.txt if /output is not writable
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)

if __name__ == "__main__":
    main()
